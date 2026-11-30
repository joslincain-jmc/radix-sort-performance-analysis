# GitHub Collaboration Guide

## 1. Initial Setup

Accept the GitHub collaborator invitation before beginning.

Clone the repository:

```bash
git clone https://github.com/joslincain-jmc/radix-sort-performance-analysis.git
cd radix-sort-performance-analysis
```

Install project dependencies:

```bash
python -m pip install -r requirements.txt
```

## 2. Branch Assignments

| Branch | Responsibility |
|---|---|
| `main` | Integrated project |
| `radix-sort` | Member 1 |
| `comparison-algorithms` | Member 2 |
| `dataset-processing` | Member 3 |
| `performance-analysis` | Member 4 |

Switch to your assigned branch:

```bash
git switch your-branch-name
```

Verify your current branch:

```bash
git branch
```

The asterisk indicates your active branch.

## 3. Before Starting Work

Check your current branch and working directory:

```bash
git status
```

Retrieve the latest changes:

```bash
git pull
```

Make sure you are working on your assigned branch before modifying files.

## 4. Saving and Uploading Changes

Review modified files:

```bash
git status
```

Stage the files you intend to commit:

```bash
git add path/to/file
```

Create a descriptive commit:

```bash
git commit -m "Describe completed changes"
```

Upload your changes:

```bash
git push
```

## 5. Commit Message Examples

- Implement LSD Radix Sort
- Add Merge Sort correctness tests
- Implement synthetic dataset generation
- Add runtime benchmarking framework
- Analyze radix base optimization
- Update experimental results

## 6. Updating Your Branch With Main

First, commit or safely save any unfinished changes.

Retrieve the latest remote changes:

```bash
git fetch origin
```

While on your assigned branch, run:

```bash
git merge origin/main
```

Upload the updated branch:

```bash
git push
```

If merge conflicts occur, communicate with the team before making changes to unfamiliar code.

## 7. Submitting Completed Work

Once your component has been implemented, tested, and documented:

1. Push your latest changes.
2. Open the repository on GitHub.
3. Create a pull request.
4. Select `main` as the base branch.
5. Select your assigned branch as the comparison branch.
6. Describe your completed work and testing.
7. Request a teammate's review.
8. Resolve any issues before merging.

## 8. Collaboration Rules

- Do not directly push individual development work to `main`.
- Do not modify another member's assigned files without communicating.
- Pull recent changes before beginning new work.
- Commit changes regularly.
- Use descriptive commit messages.
- Test code before submitting pull requests.
- Do not force-push shared branches.
- Do not upload credentials, API keys, or unnecessary large datasets.
- Communicate problems early.