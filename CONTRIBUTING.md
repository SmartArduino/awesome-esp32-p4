# Contributing

Additions are welcome, including your own project.

## What belongs here

- The project runs on, or directly supports, the ESP32-P4.
- The source is public, and the README says what the project does.
- It is not advertised as an attack tool.

There is no minimum star count. A small project that works is more useful to
readers than a popular one that has been abandoned.

## How to add a project

1. Open [`data/projects.json`](data/projects.json).
2. Add `"owner/repo"` to the `repos` array of the category that fits best.
3. If the repository's own description is empty or unclear, add a one-sentence
   entry under that category's `notes`.
4. Open a pull request. You do not need to run the build: a workflow
   regenerates both README files after the merge.

To preview locally:

```sh
GITHUB_TOKEN=<a token with no scopes> python scripts/build.py
```

Please do not edit `README.md` or `README.zh-CN.md` by hand. They are
overwritten every week.

## Boards

The board table lives in `scripts/build.py` (`BOARDS`). Corrections to specs
are welcome, with a link to the vendor page that shows the value.
