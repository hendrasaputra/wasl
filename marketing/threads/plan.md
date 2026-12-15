# Wasl Learn on Threads: why and how

Indonesian first, in your own voice ("saya", plain Threads talk). Two weeks: week 1 gives the
three reasons the site exists, week 2 shows how it is built. Captions and alt text are in
[posts.md](posts.md); images are in `out/<post-id>/`, numbered in carousel order.

The three reasons, as you gave them:
1. to learn Arabic at your own pace;
2. you learn best when a rule shows up at once in something you read every day, and an āya you
   already know is best;
3. the goal is to understand the Qurʾān better and to read the books the ʿulamāʾ wrote.

## Calendar

Dates assume week 1 starts on Monday 21 December 2026. Shift them freely.

| Date | Day | Post | Series | Images |
|---|---|---|---|---|
| 21 Dec | Mon | `w1-1-kenapa` | Why I built this (pin this one) | 6 |
| 23 Dec | Wed | `w1-2-pelan` | Reason 1: at my own pace | 2 |
| 25 Dec | Fri | `w1-3-ayat` | Reason 2: seen at once in a familiar āya | 2 |
| 27 Dec | Sun | `w1-4-kitab` | Reason 3: the Qurʾān and the books of the ʿulamāʾ | 2 |
| 28 Dec | Mon | `w2-1-teks-kitab` | How: the book texts, and the quote check | 4 |
| 30 Dec | Wed | `w2-2-korpus` | How: Qurʾān examples checked against the corpus | 2 |
| 1 Jan | Fri | `w2-3-kamus` | How: the roots dictionary | 2 |
| 3 Jan | Sun | `w2-4-terjemahan` | Translation, and who I am | 3 |

## How to post

- **Carousels**: attach the images in numeric order. Paste each image's alt text from posts.md
  into Threads' alt text field.
- **Topic**: add the topic "Belajar Bahasa Arab" to every post (Threads allows one).
- **Link**: the caption carries it; Threads makes it clickable.

## How the images were made

- `art/` holds five background plates from Nano Banana (via `agy`), with no text in them.
  Their prompts are in [art/prompts.md](art/prompts.md).
- All text is set by `render.py` with headless Chrome. Arabic is in DecoType Naskh, which draws
  every Qurʾānic mark.
- No Arabic is typed in `campaign.py`; the renderer fails if any is. It fetches each word from
  the Quranic Arabic Corpus by reference, each book quotation from the lesson data that
  validate.py checks, and each dictionary line from the entry pinned in `tools/roots.py`.
- The Indonesian lesson lines are the reviewed ones from `tools/learn_i18n.py`.
- The captions, the dictionary translations ("terjemahan bebas") and the word-card notes are
  new Indonesian, written for this campaign. Read them before posting.

```bash
python3 marketing/threads/render.py           # check, then redraw every card and posts.md
python3 marketing/threads/render.py --check   # checks only
```

The checks cover:
- captions are at most 500 characters;
- the copy says "saya", never "aku" or "-ku", and none of the stiff lesson phrasing ("keempat");
- every reference resolves, and each word under "one root" really has that root;
- each word card names the case the corpus gives;
- the counts in the copy (19 lessons, 49 roots) match the data;
- no card's content runs into its footer, and no card renders short.

## Not covered by the checks

The checks prove form, not meaning, as with every translation on the site:
- whether a caption's Indonesian reads naturally;
- whether a free translation is fair to the Arabic;
- whether a loanword (ilmu, alim, ulama, maklumat) truly comes from the root named. That is
  general knowledge, used the way a lesson's "why" may use it.

Read each one before you post it.
