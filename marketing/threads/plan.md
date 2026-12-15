# Wasl Learn on Threads: the four-week plan

Indonesian first, in your own voice ("saya", plain Threads talk): someone sharing notes while learning, not a teacher.
Every post invites corrections. Captions, polls, replies and alt text are in
[posts.md](posts.md); images are in `out/<post-id>/`, numbered in carousel order.

## Calendar

Dates assume week 1 starts on Monday 21 December 2026. Shift them freely.

| Date | Day | Post | Series | Images |
|---|---|---|---|---|
| 21 Dec | Mon | `w1-1-launch` | Opening (pin this one) | 6 |
| 23 Dec | Wed | `w1-2-kata-bismi` | A word from al-Fātiḥa | 1 |
| 25 Dec | Fri | `w1-3-tebak-ihdina` | Guess (poll) | answer image for Saturday |
| 27 Dec | Sun | `w1-4-akar-elm` | One root, many words | 2 |
| 28 Dec | Mon | `w2-1-pelajaran-1` | Lesson notes: lesson 1 | 6 |
| 30 Dec | Wed | `w2-2-kata-rabbi` | A word from al-Fātiḥa | 1 |
| 1 Jan | Fri | `w2-3-tebak-allahi` | Guess (poll) | answer image |
| 3 Jan | Sun | `w2-4-akar-rhm` | One root, many words | 2 |
| 4 Jan | Mon | `w3-1-pelajaran-2` | Lesson notes: lesson 2 | 6 |
| 6 Jan | Wed | `w3-2-kata-sirat` | A word from al-Fātiḥa | 1 |
| 8 Jan | Fri | `w3-3-tebak-tabbat` | Guess (poll) | answer image |
| 10 Jan | Sun | `w3-4-akar-ebd` | One root, many words | 2 |
| 11 Jan | Mon | `w4-1-pelajaran-4` | Lesson notes: lesson 4 | 6 |
| 13 Jan | Wed | `w4-2-kata-maghdubi` | A word from al-Fātiḥa | 1 |
| 15 Jan | Fri | `w4-3-tebak-rabbi` | Guess (poll) | answer image |
| 17 Jan | Sun | `w4-4-akar-rbb` | One root, many words | 2 |

## How to post

- **Carousels**: attach the images in numeric order. Paste each image's alt text from posts.md
  into Threads' alt text field.
- **Polls (Fridays)**: create a Threads poll with the four options listed, no image. The next
  day, reply to your own post with the "Balasan besok" text and attach the answer image.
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
- captions and replies are at most 500 characters, and poll options at most 25;
- the copy says "saya", never "aku" or "-ku", and none of the stiff lesson phrasing ("keempat");
- every reference resolves;
- each word under "one root" really has that root;
- each word card names the case the corpus gives;
- the counts quoted in captions (rabb over nine hundred times, ʿ-b-d in four of al-Kāfirūn's six
  āyas, al-ʿālamīna from ʿ-l-m) are re-counted;
- no card's content runs into its footer.

## Not covered by the checks

The checks prove form, not meaning, as with every translation on the site:
- whether a caption's Indonesian reads naturally;
- whether a free translation is fair to the Arabic;
- whether a loanword (ilmu, alam, rahmat, silaturahmi, abdi) truly comes from the root named. That is
  general knowledge, used the way a lesson's "why" may use it.

Read each one before you post it.
