# Interfaces: what goes in each field

`SKILL.md` defines the fields; this file is how to fill them. AI gets interfaces wrong more than any other part of a
solution, so sort every item with these questions, in order.

| Ask | It is |
|---|---|
| Does the solution help the person determine it? | an **output**, never a parameter, even when they could guess it beforehand (a training that helps a team set its meeting time does not take the time as a parameter) |
| Is it chosen when the solution is incorporated into a new structure (a different use case), and can it be chosen without carrying the solution out? | a **parameter** |
| Is it provided each time the solution is carried out? | an **input** |
| Is it what carrying the solution out produces, including every choice that can only be made by going through it? | an **output** |
| Is it something intended to change that is not handed back? | an **effect** |
| Is it a way of delivering, a schedule of steps, a format or a tool that another way of doing the same job could change? | part of an **implementation**, not the interface |

- **Who chooses.** A parameter is chosen by whoever builds the solution into their structure. People served inside that
  structure make their own choices inside it: those are inputs and outputs of this solution, or parameters of the
  solution they build.
- **Choosable without carrying it out.** A parameter need not be chosen at the start, but it must be possible to choose
  it then. If someone first has to go through the solution to know the value, it is an output. "They should be able to
  without having to carry out" the solution (the author's principle, 2026-12-28).
- **Few is normal.** A solution used one way may have a single parameter, or none. Do not fill the field with details of
  one implementation.
- **One solution specialized by each user.** When every user builds their own version of a shared solution, the shared
  solution is the foundational one and each user's version specializes it. Write the two interfaces separately.
- **Keep the field names** (Parameters, Inputs, Outputs, Effects). Invented labels hide which field is being filled.
- **Every solution in a flow has its own interface.** A step of a program, such as one week of a course, is a solution
  with its own parameters, inputs, outputs and effects.

## Example

A solution that trains a team to run a meeting.

- Parameter: the meeting type it is adopted for. It can be chosen before any training.
- Inputs: the team, and the meetings they currently hold.
- Outputs: the team's agreed agenda. It is not a parameter: it comes out of the training.
- Effects: members speak up more.
- Implementation, not interface: three sessions, slides, a printed worksheet.
