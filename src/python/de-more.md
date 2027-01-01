title: Versions and feeds
lead: Two more ideas that come up often: store changes in place of copies, and merge sorted lists only as far as you need.
---
## Store the changes, not the copies
You write a long text and want to go back to the version of yesterday. You do not need a full copy for each day. It is enough to know **what changed when**.

@ladder snapshot_array

@dry snapshot_array

@trick A start entry that is always found
Each position begins with `(-1, 0)`: "before all pictures, the value was 0". So the binary search always finds something, and you need no extra `if`.
@end

The same idea solves the [Time Map](#bisect): the last value at or before a time.

## Collect only what you need
Each person's posts are sorted by time. A feed is "merge k sorted lists, but stop after 3".

@ladder feed

@dry feed

@trick Negative time in the heap
Python has only a min heap. With `-time`, the newest post is the smallest entry.
@end

@say Read time or write time?
"I can build the feed when somebody reads it. That is cheap to write and slower to read. Or I copy each post into the feeds of all followers when it is written. Reading is then instant, but one post of a star costs millions of writes. I would copy for normal users and collect for stars." This comparison is the real content of the question.
@end

## Go deeper: undo and redo
Two stacks. A new action clears the redo stack. Editors work like this.

```python run Undo and redo
class Editor:
    def __init__(self):
        self.text, self.undo_, self.redo_ = "", [], []

    def write(self, s):
        self.undo_.append(self.text)
        self.redo_.clear()                  # a new action ends the old future
        self.text += s

    def undo(self):
        if self.undo_:
            self.redo_.append(self.text)
            self.text = self.undo_.pop()

    def redo(self):
        if self.redo_:
            self.undo_.append(self.text)
            self.text = self.redo_.pop()

e = Editor()
e.write("Hello"); e.write(" world"); e.undo(); print(e.text)
e.redo(); print(e.text)
```

For long texts, store the change (what was added, and where) in place of the whole text. It is the same idea as at the top of this page.

## Worked example: browser history
@ladder browser_history

@dry browser_history

## Worked example: a small file system
@ladder file_system

@dry file_system

## Common mistakes
- **Copying everything** at each version.
- **Sorting all posts** to get three of them.
- **Not handling users without posts.**

## Practise
{{snapshot_array}} {{feed}} {{time_map}} {{browser_history}} {{file_system}}
