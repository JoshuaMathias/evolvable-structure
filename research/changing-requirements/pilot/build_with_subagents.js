export const meta = {
  name: 'change-with-and-without-esoi',
  description: 'Build the same small programs with and without ESOI and change each five times, every time by a fresh agent',
  phases: [{ title: 'With ESOI' }, { title: 'Without ESOI' }],
}
const { dir, projects, runs, model, esoi } = args    // projects: [{id, asks: [..]}]; esoi: {repo, venv}; plain: a python without ESOI
const BUILT = { type: 'object', required: ['done', 'hard'], properties: { done: { type: 'string', description: 'what you changed, at most 40 words' }, hard: { type: 'string', description: 'what cost you the most effort or got in your way, naming the command, page or message; at most 60 words' } } }
const jobs = []
for (let run = 1; run <= runs; run++) for (const project of projects) for (const arm of ['esoi', 'plain']) jobs.push({ run, project, arm })
const say = {
  esoi: `Apply ESOI: read ${args.esoi.repo}/skill/evolvable-structure/SKILL.md first, and what you need of ${args.esoi.repo}/docs/ (it starts with docs/README.md). The package is installed: put ${args.esoi.venv}/bin first in PATH for "esoi" and "python", and the program may use the Python standard library and esoi.`,
  plain: `Design it as you think best. Put ${args.plain}/bin first in PATH for "python". The program may use the Python standard library only.`,
}
return (await parallel(jobs.map(({ run, project, arm }) => async () => {
  const home = `${dir}/${arm}/${project.id}-${run}`, told = []
  for (let step = 0; step < project.asks.length; step++) {
    const start = step === 0 ? `Make the folder ${home}/step-0 and write the program there.` : `The program as it is now, written by someone else, is in ${home}/step-${step - 1}. First copy that folder to ${home}/step-${step} and work only in the copy. What it does now must go on working unless the change says otherwise.`
    const one = await agent(`${start}\n\n${step === 0 ? 'What is asked' : 'The change'}: ${project.asks[step]}\n\nMore changes will follow, each made by someone who sees only the folder, and nobody knows yet which. ${say[arm]} Use no other skill, no web, and look at nothing else outside the folder. Check your work as you would for a customer; the customer's own checks are not shown to you.`, { schema: BUILT, model, phase: arm === 'esoi' ? 'With ESOI' : 'Without ESOI', label: `${arm}:${project.id}-${run}:${step}` })
    told.push(one)
    if (!one) break
  }
  return { arm, project: project.id, run, told }
}))).filter(Boolean)
