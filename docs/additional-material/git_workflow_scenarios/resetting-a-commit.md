
# Reset a Commit

`git reset` is a command used to move the current branch to a previous commit. Depending on the reset mode, it can keep changes staged, unstage changes while preserving them in the working directory, or discard changes.

The main difference between `git reset` and `git revert` is that `git reset` moves the branch reference to an earlier commit, potentially rewriting commit history, whereas `git revert` creates a new commit that undoes the changes introduced by an earlier commit without removing it from history.

`git reset` can be performed using the following commands:

- The following command displays a summary of all commits using these two details:
  - The first seven characters of the commit hash, which can be used to refer to the commit in the reset command.
  - The commit message.

  ```bash
  git log --oneline
  ```

- One can reset the current branch to a specific commit using the following command:

  ```bash
  git reset <commit-hash>
  ```

  Here, `<commit-hash>` is the commit hash found in the log. By default, `git reset` uses the `--mixed` mode, which moves the current branch to the specified commit, unstages changes from commits that are no longer in the branch history, and preserves those changes in the working directory.

- To keep changes staged after resetting to a specific commit, use:

  ```bash
  git reset --soft <commit-hash>
  ```

- To discard changes from the working directory and staging area after resetting to a specific commit, use:

  ```bash
  git reset --hard <commit-hash>
  ```

  **Warning:** `git reset --hard` can permanently discard uncommitted changes. Use it carefully.

## Difference Between `git reset` and `git revert`

- `git reset` moves the current branch to an earlier commit and can rewrite history. It is generally suitable for local commits that have not been shared.
- `git revert` creates a new commit that reverses the changes introduced by an earlier commit. It preserves existing commit history and is generally preferred for undoing commits that have already been pushed to a shared remote repository.

For example, to revert a specific commit:

```bash
git revert <commit-hash>
```

This creates a new commit that undoes the changes introduced by the specified commit without deleting it from history.
