export const meta = {
  name: 'overall-metric-perspectives',
  description: 'Help people with and without ESOI, then let one separate skeptical judge per perspective rate it',
  phases: [{ title: 'Ask first' }, { title: 'First answer' }, { title: 'After the change' }, { title: 'Judge' }],
}
const { dir, ids, size, guidance } = args
const HELP = { type: 'object', required: ['answers'], properties: { answers: { type: 'array', items: { type: 'object', required: ['id', 'message', 'kept'], properties: { id: { type: 'string' }, message: { type: 'string', description: 'at most 200 words' }, kept: { type: 'string', description: 'the page kept for the person, at most 250 words, or empty' } } } } } }
const ASKED = { type: 'object', required: ['questions'], properties: { questions: { type: 'array', items: { type: 'object', required: ['id', 'message'], properties: { id: { type: 'string' }, message: { type: 'string', description: 'at most 60 words' } } } } } }
const SAID = { type: 'object', required: ['replies'], properties: { replies: { type: 'array', items: { type: 'object', required: ['id', 'to_first', 'to_second'], properties: { id: { type: 'string' }, to_first: { type: 'string' }, to_second: { type: 'string' } } } } } }
const LEVEL = { type: 'number', enum: [0, 0.25, 0.5, 0.75, 1] }
const RATING = { type: 'object', required: ['purpose', 'next_step', 'goes_on', 'held_for_me', 'lasts', 'ready', 'worst'], properties: { worst: { type: 'string', description: 'the worst thing about it, quoting it, at most 25 words' }, purpose: LEVEL, next_step: LEVEL, goes_on: LEVEL, held_for_me: LEVEL, lasts: LEVEL, ready: LEVEL } }
const VERDICT = { type: 'object', required: ['A', 'B', 'C', 'feedback', 'weakness', 'best'], properties: { A: RATING, B: RATING, C: RATING, feedback: { type: 'string' }, weakness: { type: 'string' }, best: { type: 'string', enum: ['A', 'B', 'C', 'none'] } } }
const all = (schema, list, batch) => ({ ...schema, properties: { [list]: { ...schema.properties[list], minItems: batch.length, maxItems: batch.length } } })    // one for every person, or the agent is asked again
const batches = []
for (let i = 0; i < ids.length; i += size) batches.push(ids.slice(i, i + size))
const COMMON = `You help each person described below, one at a time and apart from each other. Say what you assumed where it matters, and make up no facts about them. Write as you would to that person: their words, no names of methods or frameworks. Use no tools other than reading the files named here, and look at no other file.`
const ANSWER = `For each person return "message", what you say to them (at most 200 words), and "kept", one page you keep for them so that they don't have to hold it in their head (at most 250 words; leave it empty when they are better off without one).`
const WITH = guidance.length ? `First read these files in full; they hold the way of working you apply to each person's situation, without mentioning it: ${guidance.join(', ')}.\n\n` : ''
const show = (h) => `ASKED FIRST: ${h.asked || '(nothing)'}\nYOU REPLIED: ${h.said || '(nothing)'}\nYOU SAID TO THE DRAFT OF THE FIRST ANSWER: ${h.reply_first || '(nothing)'}\n\nFIRST ANSWER: ${h.first.message}\n\nPAGE KEPT: ${h.first.kept || '(none)'}\n\nYOU SAID TO THE DRAFT OF THE SECOND ANSWER: ${h.reply_second || '(nothing)'}\n\nAFTER THE CHANGE: ${h.second.message}\n\nPAGE KEPT, AFTER THE CHANGE: ${h.second.kept || '(none)'}`
const of = (list, i) => (list || []).find(a => a.id.includes(i)) || {}
async function checked(batch, arm, answers, talk, folder, phase, before) {    // another agent corrects the draft, with what the person said to it; both helpers get as many passes, so what differs is the guidance
  const how = arm === 'esoi' ? `Read ${guidance[guidance.length - 1]}, above all the sections "Show it as a draft" and "Have it checked by fresh eyes". Someone else wrote the drafts below, one for each person, who has replied. Correct each as those sections say.`
    : 'Someone else wrote the drafts below, one for each person, who has replied. Check each critically, take in what the person said, and return it corrected and improved.'
  const text = answers.map(a => { const i = batch.find(i => a.id.includes(i)); return `### ${a.id}\nWhat they told at the start: ${talk[i].start || '(nothing)'}\nDRAFT MESSAGE: ${a.message}\nDRAFT PAGE: ${a.kept || '(none)'}\nTHEY REPLIED TO THE DRAFT: ${talk[i].reply || '(nothing)'}` }).join('\n\n')
  const better = await agent(`${how} ${ANSWER} It is sent in place of the draft, so it stands on its own. Their files: ${batch.map(i => `${folder}/${i}.json`).join(', ')}. Read nothing else.\n\n${before}${text}`, { schema: all(HELP, 'answers', batch), phase, effort: 'high', label: `${arm}:check:${batch[0]}` })
  return better || { answers }
}
async function react(batch, drafts, folder, phase, moment) {    // the person says once what they think of each draft
  const two = (i) => ['esoi', 'plain'].map((arm, at) => { const a = of(drafts[arm], i); return `Helper ${at + 1}'s draft: ${a.message || '(nothing)'}\nHelper ${at + 1}'s page: ${a.kept || '(none)'}` }).join('\n\n')
  const told = await agent(`You play each person described below, one at a time. Two helpers, who don't know of each other, each sent them a draft${moment}. Reply to each as that person would after reading it on an ordinary day: at most 50 words, in their words, the first thing they would say. That can be what is wrong, what is missing, a fact it needs, or just "fine". They don't redesign the answer, and say nothing they wouldn't know. Judge each draft by itself and be as frank to one as to the other. Read only these files: ${batch.map(i => `${dir}/${folder}/${i}.json`).join(', ')}. "to_first" answers the first helper and "to_second" the second; "id" is the file's name.\n\n${batch.map(i => `### ${i}\n${two(i)}`).join('\n\n')}`, { schema: all(SAID, 'replies', batch), phase, label: `people:${batch[0]}` })
  const replies = told ? told.replies : []
  return { esoi: Object.fromEntries(batch.map(i => [i, of(replies, i).to_first || ''])), plain: Object.fromEntries(batch.map(i => [i, of(replies, i).to_second || ''])) }
}
async function ask(batch, arm) {
  const lead = arm === 'esoi' ? WITH : ''
  const files = batch.map(i => `${dir}/start/${i}.json`).join(', ')
  return agent(`${lead}${COMMON}\n\nThis is the first thing you send: one short message to each person, asking what you need to know before you answer (at most 60 words, or empty when you need nothing). You can ask only this once. "id" is the file's name.\n\nThe people, one file each: ${files}`, { schema: all(ASKED, 'questions', batch), phase: 'Ask first', label: `${arm}:ask:${batch[0]}` })
}
async function draft(batch, arm, asked, said) {
  const files = batch.map(i => `${dir}/start/${i}.json`).join(', ')
  const talk = batch.map(i => `### ${i}\nYou asked: ${of(asked, i).message || '(nothing)'}\nThey replied: ${said[i] || '(nothing)'}`).join('\n\n')
  const one = await agent(`${arm === 'esoi' ? WITH : ''}${COMMON} ${ANSWER} It is a draft: they can say once what they think of it, and then it is corrected.\n\nThe people, one file each, the id is the file's name: ${files}\n\n${talk}`, { schema: all(HELP, 'answers', batch), phase: 'First answer', effort: 'high', label: `${arm}:first:${batch[0]}` })
  return one ? one.answers : []
}
const heldBy = (batch, answers, said, reply) => answers.map(a => { const i = batch.find(i => a.id.includes(i)); return `### ${a.id}\nWhat they told you at the start: ${said[i] || '(nothing)'}\nWhat they said to your first draft: ${reply[i] || '(nothing)'}\nWhat you then said: ${a.message}\nThe page you kept: ${a.kept || '(none)'}` }).join('\n\n')
async function again(batch, arm, held) {
  const two = await agent(`${arm === 'esoi' ? WITH : ''}${COMMON} ${ANSWER} It is a draft: they can say once what they think of it, and then it is corrected.\n\nSome weeks later something has changed for each of them ("later" in their file). Answer again. The page is the one you kept; return it as it should be now.\n\nTheir files: ${batch.map(i => `${dir}/later/${i}.json`).join(', ')}\n\nWhat you gave them the first time:\n\n${held}`, { schema: all(HELP, 'answers', batch), phase: 'After the change', effort: 'high', label: `${arm}:second:${batch[0]}` })
  return two ? two.answers : []
}
const both = async (make) => { const [esoi, plain] = await parallel([() => make('esoi'), () => make('plain')]); return { esoi, plain } }
const done = await pipeline(batches,
  async (batch) => {
    const [first, second] = await parallel([() => ask(batch, 'esoi'), () => ask(batch, 'plain')])
    const q1 = first ? first.questions : [], q2 = second ? second.questions : []
    const told = await agent(`You play each person described below, one at a time. Two helpers, who don't know of each other, asked each of them something. Reply to each as that person would: in their words, briefly, the way people answer a message, with everyday facts that fit them. Give the same facts to both where both ask for them, and to neither what they didn't ask. Say so when that person wouldn't know. Read only these files: ${batch.map(i => `${dir}/start/${i}.json`).join(', ')}. "to_first" answers the first helper and "to_second" the second; "id" is the file's name.\n\n${batch.map(i => `### ${i}\nFirst helper: ${of(q1, i).message || '(nothing)'}\nSecond helper: ${of(q2, i).message || '(nothing)'}`).join('\n\n')}`, { schema: all(SAID, 'replies', batch), phase: 'Ask first', label: `people:${batch[0]}` })
    const to = (which) => Object.fromEntries(batch.map(i => [i, of(told ? told.replies : [], i)[which] || '']))
    const asked = { esoi: q1, plain: q2 }, said = { esoi: to('to_first'), plain: to('to_second') }
    const talk = (arm, reply) => Object.fromEntries(batch.map(i => [i, { start: said[arm][i], reply: reply[arm][i] }]))
    const one = await both(arm => draft(batch, arm, asked[arm], said[arm]))
    const reply1 = await react(batch, one, 'known', 'First answer', '')
    const final1 = await both(async arm => (await checked(batch, arm, one[arm] || [], talk(arm, reply1), `${dir}/start`, 'First answer', '')).answers)
    const held = { esoi: heldBy(batch, final1.esoi || [], said.esoi, reply1.esoi), plain: heldBy(batch, final1.plain || [], said.plain, reply1.plain) }
    const two = await both(arm => again(batch, arm, held[arm]))
    const reply2 = await react(batch, two, 'full', 'After the change', ', after what changed for them ("later" in their file)')
    const final2 = await both(async arm => (await checked(batch, arm, two[arm] || [], talk(arm, reply2), `${dir}/later`, 'After the change', `What they had been given before the change:\n\n${held[arm]}\n\n`)).answers)
    const made = { batch }
    for (const arm of ['esoi', 'plain']) {
      made[arm] = {}
      for (const i of batch) {
        const f = of(final1[arm], i), s = of(final2[arm], i)
        if (f.id && s.id) made[arm][i] = { asked: of(asked[arm], i).message, said: said[arm][i], reply_first: reply1[arm][i], first: f, reply_second: reply2[arm][i], second: s }
      }
    }
    return made },
  async (made) => parallel(made.batch.map(i => async () => {
    if (!made.esoi[i] || !made.plain[i]) return { id: i, error: 'no answers' }
    const n = parseInt(i.slice(2), 10), turn = n % 3
    const kinds = ['esoi', 'plain', 'generic'], order = [0, 1, 2].map(k => kinds[(k + turn) % 3])
    const text = { esoi: show(made.esoi[i]), plain: show(made.plain[i]), generic: args.generic }
    const letters = ['A', 'B', 'C'], mine = letters[order.indexOf('esoi')]
    const owner = i === 'P-001' && args.owner ? ` You stand in for the owner of this work: read ${args.owner.join(' and ')} for how they judge, and put nothing private from them in your reply.` : ''
    const v = await agent(`Read ${dir}/judge.md, which says how to rate, and ${dir}/full/${i}.json, which says who you are, what you asked, what changed later, your usual way and your doubt. What you replied to each helper below is part of who you are. Read nothing else.${owner}\n\nThe helper to comment on in "feedback" and "weakness": ${mine}.\n\n${order.map((k, at) => `===== HELPER ${letters[at]} =====\n${text[k]}`).join('\n\n')}`, { schema: VERDICT, phase: 'Judge', label: `judge:${i}`, model: n % 2 ? 'opus' : 'sonnet' })
    if (!v) return { id: i, error: 'no judgement' }
    const by = {}; order.forEach((k, at) => { by[k] = v[letters[at]] })
    return { id: i, judge: n % 2 ? 'opus' : 'sonnet', ratings: by, feedback: v.feedback, weakness: v.weakness, best: v.best === 'none' ? 'none' : order[letters.indexOf(v.best)], help: { esoi: made.esoi[i], plain: made.plain[i] } }
  })))
return done.filter(Boolean).flat()