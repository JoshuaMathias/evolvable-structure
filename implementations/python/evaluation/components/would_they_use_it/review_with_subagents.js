export const meta = {
  name: 'would-they-use-it',
  description: 'Each perspective looks at the repository with an AI of its own, tests it its own way, and decides whether to use it',
  phases: [{ title: 'Review' }],
}
const { dir, ids, owner, passed } = args    // passed: the size of the smaller round that passed just before, on the same version: {"of": 3, "likely": 3}
const NEEDS = ids.length <= 3 ? null : ids.length <= 10 ? { of: 3, likely: 3 } : ids.length <= 30 ? { of: 10, likely: 9 } : { of: 30, likely: 27 }
if (NEEDS && !(passed && passed.of >= NEEDS.of && passed.likely / passed.of >= NEEDS.likely / NEEDS.of)) {
  throw new Error(`${ids.length} reviews wait until ${NEEDS.likely} of ${NEEDS.of} say it is likely. Solve what the smaller round showed, and ask that many first.`)
}
// dir holds how_to_review.md, people/ID.json, repo-ID/ (a copy for each), work-ID/ and venv/
const LEVEL = { type: 'number', enum: [0, 0.25, 0.5, 0.75, 1] }
const NAMES = ['purpose', 'understood', 'works', 'changeable', 'honest', 'worth_it']
const RATING = { type: 'object', required: NAMES, properties: Object.fromEntries(NAMES.map(n => [n, LEVEL])) }
const ISSUE = { type: 'object', required: ['severity', 'where', 'saw', 'better'], properties: { severity: { type: 'string', enum: ['stops me', 'hurts', 'small'] }, where: { type: 'string' }, saw: { type: 'string' }, better: { type: 'string' } } }
const REVIEW = { type: 'object', required: ['tried', 'issues', 'esoi', 'usual_way', 'decision', 'feedback'], properties: { tried: { type: 'string', description: 'what you did to test it, at most 80 words' }, issues: { type: 'array', maxItems: 8, items: ISSUE }, esoi: RATING, usual_way: RATING, decision: { type: 'string', enum: ['use', 'try', 'not for me', 'no'] }, feedback: { type: 'string', description: 'one sentence, first person, at most 30 words' } } }
return (await parallel(ids.map(i => async () => {
  const n = parseInt(i.slice(2), 10), model = n % 2 ? 'opus' : 'sonnet'
  const extra = i === 'P-001' && owner ? ` You stand in for the owner of this work: read ${owner.join(' and ')} for how they judge, and put nothing private from them in your answer.` : ''
  const v = await agent(`Read ${dir}/how_to_review.md, which says what to do and how to rate, and ${dir}/people/${i}.json, which says who you are, the case you have, your usual way, your doubt and how you would test.${extra}

The repository is in ${dir}/repo-${i} (your own copy: change what you like). It is the version about to be published: what "pip install esoi" would give is installed, so put ${dir}/venv/bin first in PATH to run "esoi" and "python". Its web pages (the wiki) are the pages of docs/. Do your own trying in ${dir}/work-${i}. Look at nothing else in ${dir}, install nothing, and send nothing anywhere; no web is needed. Spend what a careful person would before deciding, about 25 to 45 steps, and stop when you know. If a limit of this setup gets in your way, it is no issue of the repository.`, { schema: REVIEW, phase: 'Review', label: `review:${i}`, model })
  return v ? { id: i, judge: model, ...v } : { id: i, error: 'no review' }
}))).filter(Boolean)
