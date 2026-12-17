# Git LFS in this repo

These files go through **Git LFS**. The rules are in the root
[`.gitattributes`](../.gitattributes):

| Files | Examples |
|---|---|
| Every PDF (`*.pdf`, `*.PDF`) | Disclosure packages, ratified offer documents, insurance quotes, reports |
| Images in a Matterport archive (`listings/*/matterport/**/*.jpg`, `*.png`) | 360° panoramas, tour stills, floor plans |
| 3D model files (`*.dam`, `*.glb`, `*.obj`, `*.ktx2`) | Matterport mesh, exported glTF/OBJ models, textures |

Git history stores a small pointer for each of these files. The real file
lives on the GitHub LFS server and in `.git/lfs/objects`, which all worktrees
share.

Everything else stays in plain git. That includes listing photos (`photos/`,
`photos-preflip/`), about 2-3 MB per listing, and the `README.md` and
`model.json` inside a Matterport archive.

### Why the split

A Matterport archive is about 90 MB of 1-8 MB images, written once. Listing
photos are about 120 KB each. JPEGs barely compress in git, so each archive
would add its full size to every clone's history for good. Moving all photos
to LFS would not shrink the history already pushed. That needs a history
rewrite (`git lfs migrate import`), which changes every commit ID and forces a
force-push to `main`. Reconsider it if `.git` gets near 1 GB.

Before you add a new kind of large binary (video, drone footage, point clouds),
add its rule to `.gitattributes` in the same commit as the first file, or
earlier.

## Layout

A listing's documents live inside its own folder, next to the analysis that
cites them:

```text
listings/<slug>/
  disclosure-package/   seller disclosure package (PDFs, seller's numbering)
  offer/                ratified contract, counters, appraisal (where one exists)
  insurance/            carrier quotes (where one exists)
  closing/              settlement statement, title report, final contract set
                        (where one exists)
  matterport/           archived 3D tour: panos/, photos/, 3d/ in LFS;
                        README.md and model.json in plain git (where one exists)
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
- **Don't churn large files.** GitHub counts every pushed LFS version against
  the storage quota (10 GiB free), and removing one means contacting GitHub
  support or deleting the repo. Re-rendering a Matterport archive adds another
  ~90 MB.
- **New worktrees** check out the real PDFs from the shared local LFS store.
  They download nothing for objects you already have.

## Checks

```sh
git lfs ls-files     # every PDF and Matterport image/3D file should be listed
git lfs fsck         # pointers and local objects are consistent
git lfs status       # what the next commit sends to LFS
```

A PDF (or Matterport image) that `git lfs ls-files` does not list was committed
as a raw blob. That
happens when the file was added before `git lfs install` ran on the machine.
Convert it with `git add --renormalize <path>` and commit.

## History

The repo used to be managed with jj, which does not support LFS. The PDFs
lived on an orphan `disclosures` branch, checked out as a gitignored worktree,
and each `listings/<slug>/disclosure-package` was a symlink into it. On
2026-12-08 the packages moved into `main` as regular LFS-tracked files (content
from `disclosures` @ `d89dd0e`). The `disclosures` branch is no longer used.
