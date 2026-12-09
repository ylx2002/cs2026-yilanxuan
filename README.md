# CS Fundamentals 2026 · Tohoku University

Course page: <https://cs2026-tohoku.vercel.app>

## Download (one time)

In VS Code terminal:
```bash
git clone https://github.com/quangvnai/cs2026-tohoku.git
```

Then in VS Code: **File → Open Folder** → `cs2026-tohoku`.

## Update (before each lecture)

Commit your work first. Then:

```bash
git pull
```

After Lecture 3 (you renamed the course repo to `course`), use:

```bash
git pull course main
```

## Problems?

If you see `Make sure you configure user.name`, run:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## Submit your work (from Lecture 3)

Make an empty **public** repository on GitHub (no README). Then, one time:

```bash
git remote rename origin course     # the course repo gets the name "course"
git remote add origin https://github.com/<your-account>/cs2026-<your-name>.git
git push -u origin main
```

After that, `git push` sends new commits to your repository.
To get new exercises from the course repo, use `git pull course main`.
On the course page, click **Submit** in the lecture row and paste the link of your repository.
