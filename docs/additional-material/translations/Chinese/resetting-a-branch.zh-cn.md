# 重置一个分支

`git reset` 会移动当前所在的本地分支。假设你想让 `stage` 指向与 `master` 相同的提交。重置 `stage` 不会改变 `master`。

## 先保存自己的工作

运行 `git status` 检查工作区。如果有未提交的更改，请先提交，或用 `git stash push -u` 暂存这些更改和未跟踪的文件。

**注意：** `--hard` 会丢弃已跟踪文件中尚未提交的更改，包括已放入暂存区的更改。如果还想保留 `stage` 原来的提交历史，请在重置前运行 `git branch stage-backup stage` 创建备份分支。

## 示例

假设两个分支都已在本地存在。请先切换到 `stage`，确认切换成功后再执行第二条命令。

```sh
git switch stage
git reset --hard master
```

运行 `git rev-parse stage master`。如果输出的两行提交 ID 相同，就说明两个分支已指向同一个提交。
