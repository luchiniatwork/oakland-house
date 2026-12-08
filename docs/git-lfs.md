# Git LFS in this repo

Every PDF in the repo goes through **Git LFS**. That covers disclosure packages,
ratified offer documents, insurance quotes and reports. The rule is in the root
[`.gitattributes`](../.gitattributes):

```gitattributes
*.pdf filter=lfs diff=lfs merge=lfs -text
*.PDF filter=lfs diff=lfs merge=lfs -text
```

Git history stores a small pointer for each PDF. The real file lives on the
GitHub LFS server and in `.git/lfs/objects`, which all worktrees share.
Photos and other images (`*.jpg`, `*.png`) stay in plain git.

## Layout

A listing's documents live inside its own folder, next to the analysis that
cites them:

```text
listings/<slug>/
  disclosure-package/   seller disclosure package (PDFs, seller's numbering)
  offer/                ratified contract, counters, appraisal (where one exists)
  insurance/            carrier quotes (where one exists)
```

## Setup (once per machine)

`git-lfs` comes with the nix dev shell (`nix develop`). Register the LFS filters
and hooks once:

```sh
git lfs install
```

This adds the `filter.lfs.*` settings to your global git config and puts the
`pre-push`, `post-checkout`, `post-commit` and `post-merge` hooks in the repo.
`git lfs env` shows the current state.

A fresh clone then downloads the real PDFs by itself:

```sh
git clone git@github.com:luchiniatwork/oakland-house.git
```

If git-lfs was not installed when you cloned (the PDFs are ~130-byte text
pointers), run `git lfs install && git lfs pull`.

## Daily use

- **Add documents**: save them in `listings/<slug>/disclosure-package/` (or
  `offer/`, `insurance/`), then commit as usual. `.gitattributes` sends them
  to LFS.
- **Push**: `git push`. The `pre-push` hook uploads the new LFS objects.
- **New worktrees** check out the real PDFs from the shared local LFS store.
  They download nothing for objects you already have.

## Checks

```sh
git lfs ls-files     # every PDF should be listed
git lfs fsck         # pointers and local objects are consistent
git lfs status       # what the next commit sends to LFS
```

A PDF that `git lfs ls-files` does not list was committed as a raw blob. That
happens when the file was added before `git lfs install` ran on the machine.
Convert it with `git add --renormalize <path>` and commit.

## History

The repo used to be managed with jj, which does not support LFS. The PDFs
lived on an orphan `disclosures` branch, checked out as a gitignored worktree,
and each `listings/<slug>/disclosure-package` was a symlink into it. On
2026-12-08 the packages moved into `main` as regular LFS-tracked files (content
from `disclosures` @ `d89dd0e`). The `disclosures` branch is no longer used.
