# Reset a commit

```reset``` is the command which can be used when we want to move the branch pointer back to a previous commit. Depending on the mode used, changes made after that commit may be kept or discarded.<br/>
The main difference between resetting and reverting a commit is that ```git reset``` moves the branch pointer to a previous commit (optionally keeping or discarding subsequent changes), while ```git revert``` creates a *new* commit that undoes the changes of a specific commit without rewriting or removing existing history. <br/>

```git reset``` can be achieved using following commands:
- The following command will give summary of all the commits using following two parameters:
   
     - The first seven characters of the commit hash - this is what we need to refer to in our **reset** command.
     - the commit message
  
   ```
   git log --oneline
   ```
 
   
- One can reset repository back to the specific commit using following command: <br />
  ```git reset commithash```
  where commithash being the first 7 characters of the commit hash we found in the log

### Reset modes

```git reset``` supports three modes that control what happens to changes made after the target commit:

- **```--soft```** — Moves the branch pointer only. All changes after the target commit are kept and staged, ready to be recommitted.
  ```
  git reset --soft <commithash>
  ```

- **```--mixed```** *(default)* — Moves the branch pointer and unstages the changes. Changes are preserved in the working directory but are no longer staged.
  ```
  git reset --mixed <commithash>
  ```
  Running ```git reset <commithash>``` without a flag uses this mode.

- **```--hard```** — Moves the branch pointer and permanently discards all changes after the target commit from both the staging area and the working directory.
  ```
  git reset --hard <commithash>
  ```
  > **Warning:** ```git reset --hard``` is irreversible. Any uncommitted or unstaged changes will be permanently lost. Use with caution, especially on shared or public branches.
