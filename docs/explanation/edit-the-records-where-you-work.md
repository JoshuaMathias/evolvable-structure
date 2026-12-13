# Edit the records where you work

The records of an intent are CSV files, because code, checks and tools read them. A person should not have to work in CSV. This page says
where the records are, how to read and change them on GitHub or in an editor, what the tools do with a change, and how a copy that
people edit in another system is kept in step.

## Where the records are

Each solution's records sit in the folder that holds its code (see [records beside the code](../reference/records-beside-code.md)): up to five
files there, `problems.csv`, `ideals.csv`, `solutions.csv`, `implementations.csv` and `metrics.csv`. An intent's own record is its
`intent.csv`. So the top intent's record is in the `esoi` folder and its other records are in the folders beside the code, not in one place.
To find any record from its id:

```
esoi records where some-record-id
```

It prints the file, the row and the page that shows the record.

## Read and edit on GitHub

Every folder that holds records has a page, `RECORDS.md`, generated from them: each record is a section named by its id, its fields are written
`**Name**: text`, and every id that names another record is a link, so you can walk the whole network by clicking. An intent's page links
its parent and its sub-intents and shows, for each solution, the implementation chosen now. The README of the folder links to it.

You can edit the fields in that page, on GitHub's own editor or on your machine. Change the text after a field's name, fill a field that is
listed as not filled in, add a bullet to a list, or add a section headed `### new` to start a record. The details of the format are in
[the records page reference](../reference/records-page.md), and the steps are in [Edit records on a page](../how-to/edit-records-on-a-page.md).

## What happens next

Commit your edit, then run `esoi records apply`. It compares, field by field, the page, the CSV file and what both held when the page was last
made, and then:

- a field only you changed is written to the CSV file (only that cell), and marked as a person's change;
- a field only the records changed makes the page out of date, and it is regenerated;
- a field changed on both sides is listed with both texts, and neither is touched until you choose.

`esoi check` tells you when you have not applied an edit ("has changes a person made that are not applied to the records"), and when a page is out
of date. `esoi check --write-docs` applies clean edits and regenerates the pages, and never overwrites an edit that has not been applied.

For one field from a terminal there is `esoi records set ID FIELD VALUE`, and `esoi records edit ID` opens a record in your editor.

## Keep a copy in another system in step

Some people will edit the records in a system other than the repository: a shared document, a database or a hosted tool. The records of one
intent can be kept in step with such a copy, in both directions and field by field, with `esoi remote status|pull|push|sync`. The system itself
sits behind a small adapter that your repository names in its configuration, so the library knows nothing about any one system. A field edited there
and another edited here both survive; a field changed on both sides keeps the other system's text and reports yours; deletions wait for a flag.
See [Remote sync](../reference/remote-sync.md) for the contract and [Keep an intent's records in step with a remote copy](../how-to/sync-records-with-a-remote-copy.md) for the steps.

## Why it is built this way

The CSV files stay the one place code reads, so nothing that works today changes. The pages, the command line and the remote copy are three
ways for a person to reach the same records, and they share one writer of a row and one three-way merge, so each is measured against the same
idea: [records edited where people work](../reference/records-page.md).
