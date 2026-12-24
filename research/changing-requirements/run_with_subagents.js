export const meta = {
  name: 'changing-requirements',
  description: 'Each arm builds each program and extends it through its checkpoints, every time by a fresh agent',
  phases: [{ title: 'Build and extend' }],
}
const { run, programs, model, esoi } = args    // programs: [{arm: 'A'|'B'|'C', problem, from, to}] in an order drawn by lot; prepare.py wrote tasks/ARM/PROBLEM-N.md and snap.sh into run
const DONE = { type: 'object', required: ['done', 'hard'], properties: { done: { type: 'string', description: 'what you did, at most 30 words' }, hard: { type: 'string', description: 'what got in your way, naming the command, page or message; at most 40 words' } } }
const WITH = esoi ? `\n\nApply ESOI while you do it. Read ${esoi.repo}/skill/evolvable-structure/SKILL.md first, then what you need from ${esoi.repo}/docs/how-to/write-code-that-can-keep-improving.md and the pages it links to. The command is ${esoi.bin}/esoi. If the program itself imports esoi, put this line in requirements.txt: esoi @ file://${esoi.wheel}` : ''
return (await parallel(programs.map(({ arm, problem, from, to }) => async () => {
  const told = []
  for (let n = from; n <= to; n++) {
    const work = `${run}/work/${arm}/${problem}`
    const ask = `Your task is in ${run}/tasks/${arm}/${problem}-${n}.md. Read it and do it in the folder ${work}${n > 1 ? ', which holds the program as it is now' : ' (it exists)'}. Work only there.${arm === 'C' ? WITH : ''}\n\nUse no skill${arm === 'C' ? ' other than that one' : ''} and no web, except to install packages. Never run rm: leave files you don't need, or move them to ${run}/unused/. Start no process that outlives your work. When you are done, run this as your last command: sh ${run}/snap.sh ${arm} ${problem} ${n}`
    let one = await agent(ask, { schema: DONE, model, label: `${arm}:${problem}:${n}`, phase: 'Build and extend' })
    if (!one) one = await agent(`${ask}\n\nSomeone began this and was interrupted; go on from what is there.`, { schema: DONE, model, label: `${arm}:${problem}:${n}:again`, phase: 'Build and extend' })
    told.push(one)
  }
  return { arm, problem, told }
}))).filter(Boolean)
