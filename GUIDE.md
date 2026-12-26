# Armin's English Stories: production guide

YouTube channel: Armin's English Stories (@ArminsEnglishStories). Metricool brand id 9296421, time zone Europe/Istanbul.
One episode per day, in the order of PLAN.md. This repo is PUBLIC: never add personal data, textbooks or textbook names.

## What every episode must be
- PRIORITY (owner's decision, 27 December 2026): teaching comes first. The aim is that a beginner really learns something in every lesson. The drawing style stays 2D: no 3D, do not suggest it again. Small picture improvements are welcome, but never at the cost of the lesson, the story or a clean result. When time or usage is short, spend it on script, clear teaching and checks.
- Teaching check before the voice is made: can a beginner answer the 5 test questions only from what the story showed? Is every target word heard at least 3 times and seen at least once? Is any word above A1 left that is not explained by the picture? Fix it first.
- FOR ALL AGES, NOT A CHILDREN'S SHOW (owner's wish, 27 December 2026). Children may watch, but a 30 or 60 year old must never feel that it is made for small children. Adult main characters with adult problems: work, money, neighbours, travel, a new city, family, love, mistakes, health. No baby voices, no nursery music, no scolding or "good boy, bad boy" stories, no shouting faces everywhere. Humour that adults like too. Never set madeForKids to true and never say "kids" in titles, tags or descriptions.
- Global audience. Everything on screen, title and description in English. Subtitles in English, Turkish, Spanish, Portuguese, Arabic, Indonesian. Title and description translated into the last five.
- Original story. Do not copy text from any book, film or other channel, and no known characters. Never name a textbook.
- About 10 minutes (owner's decision, 27 December 2026; episode 1 was 5 minutes), about 1,000 to 1,150 words at the level in PLAN.md, short sentences, slow voice (speeds in tts.py stay as they are; the owner likes the voices).
- The problem starts in the first 10 seconds. A real goal, a deadline or a secret, at least one setback, and a surprise near the end.
- Ten minutes must come from MORE STORY, never from repetition or slower speech. The owner rejected an earlier 10-minute video because it was long and repetitive. Plan 5 or 6 chapters before writing. Each has its own place or situation, a new event and a small open question at its end, with one big turn near the middle. Key words come back in new situations, not in repeated lines. Before making the voice, read the script once as a bored viewer and cut or replace every part where nothing new happens. If the story only carries 8 minutes, make it 8.
- Change the picture often: a new shot at least every 6 to 8 seconds, at least 5 different backgrounds.
- At most 5 speaking characters. Armin is the main one. 6 to 8 key words plus the grammar target, repeated naturally, not as a list.
- NO TEMPLATE STORIES. Read the scripts of the last episodes first. Change the place, the kind of problem, the structure and the ending. YouTube may refuse to pay for repetitive, mass-produced videos, and viewers get bored. Do not repeat "Armin asks person after person the same question".
- VIEWERS MUST SEE THAT THIS IS A COURSE, not random stories (owner's wish, 27 December 2026). In every episode: (1) after the opening scene, at most 4 seconds, a card "Lesson N of 40", the topic and the grammar; (2) the story really teaches the topic: every key word is said clearly, shown as a picture or label, and used in at least 3 different situations; (3) after the story the "Today you learned" card; (4) at the end the next lesson and its topic; (5) the block "LESSON N OF 40" in the description and in the translations, and "Lesson N of 40" in the comment, as in episode 1. Words from earlier lessons come back. Say "course" and "lesson"; never name or hint at a textbook or publisher.
- Each episode works alone. World so far: Armin is Turkish, 24, a new teacher. Rosa (Argentina) is the head teacher, and a clown on Sundays. Yuki (Japan) is a student. Adam (Poland) is a cook. Ana (Brazil) works at the airport information desk.
- LESSON SHAPE for 10 minutes (from what 15,900 comments ask for):
  1. Story, about 7 minutes, with the course card after the opening scene. Two or three times the picture freezes for 10 to 15 seconds and Armin explains ONE thing in very simple words with a picture (for example: one man = he is, one woman = she is). Say why, not only what.
  2. "Today you learned", 20 to 30 seconds: the words with pictures and the grammar pattern.
  3. "Now you speak!", about 60 to 75 seconds: 5 useful sentences from the story. Armin says it, silence long enough to repeat, then once more. Then one small dialogue in which the viewer answers for himself ("What do you do?" "I'm a ..."). The most common problem of learners is "I understand, but I can't speak".
  4. "Test", 5 questions with 4 seconds each, and at the end "How many points? Write your score in the comments!" People love to post a score.
  5. One personal question to answer with today's grammar, then the next lesson in one sentence.
  Episode 1 (version 2) already has parts 2 to 5: function lesson() in ep.py (shots sum1 to sum3, say0 to say5, talk0 to talk3, score) and quiz1 to quiz5, silent music in mix.py. Reuse and adapt them, with a new look or idea now and then.

## Steps
1. `bash engine/new.sh NN`, then work in /home/claude/work/NN. It holds a copy of the last episode.
2. Write script.txt. `#n` scene, `@shot` or `@shot:Name` (close-up), `!1.5` extra pause, `Speaker: text`. Speakers and voices are in tts.py (V); add new ones there and in rig.py (K).
3. `python3 tts.py` makes voice.wav and tl.json (about 3 minutes).
4. Rewrite ep.py for the new story: SH (shots, cast, camera), inserts, props, quiz Q, splash, clock or other tension device. New backgrounds go in bg.py. ep.py finds lines with tt('text'), so update every tt() call. Do the same in mix.py and thumb.py.
5. Draw stills with `python3 ep.py s SECONDS...`, one for every shot and every key moment. LOOK at them all. Fix cropped heads, covered faces, text overlaps, wrong props, missing glyphs.
6. `python3 mix.py`, then `bash build.sh Armin_A1_NN_Title_Words.mp4`. Look at 8 or more frames from the finished file.
7. thumb.py: "SLOW ENGLISH", level badge, 2 to 4 word hook, big face with a clear emotion, no spoiler (see the cover rules under Lessons learned). 1280x720 jpg. Look at it.
8. tr.txt (one translation per tl.json segment), for tr, es, pt, ar and id, then `python3 subs.py Armin_A1_NN`. Also write Armin_A1_NN_Translations.txt (translated title, at most 100 characters, and description per language) in the format of videos/Armin_A1_01_Translations.txt.

9. Write Armin_A1_NN_Description.txt (the full English description, same as in the upload, as in episode 1).
10. Write Armin_A1_NN_Comment.txt, the channel's own comment under the video, in English at the episode's level, at most 4 short lines: one easy question that viewers can answer with the grammar of the episode, an invitation to write the test score or "Lesson N done", one honest invitation to subscribe, one teaser for the next episode. New wording every time, no links except the test, no begging, no invented numbers. The workflow posts it once after the video is public. YouTube offers programs no way to pin it.

11. Online test, 20 questions (owner's wish, 27 December 2026). Public site https://arminenglish.github.io, repository arminenglish/arminenglish.github.io. Copy engine/test/01.html to engine/test/NN.html and change: page title and claude:search text, header, all 20 questions, every "Lesson 1", "Lesson 2" and the score text. Only words and grammar that this lesson or an earlier one taught, from easy to hard, mixed question types (choose, flag or picture, find the mistake, word order), exactly one right answer each, a short reason for every answer, 2 or 3 questions from earlier lessons, 1 from the story. If a lesson needs other pictures, draw them with the engine. Then `python3 engine/test/build.py NN /path/to/arminenglish.github.io`, add a line to its index.html above "next lesson here", open the page with Playwright, answer all questions, look at it at 400 px width, push. Shell commands cannot reach that site: check with the WebFetch tool that https://arminenglish.github.io/N/ loads and shows the right lesson (a few minutes after the push; "Loading the first question" is normal there, because WebFetch runs no scripts) before the link goes into any text.
    The test page can be public before the video. Put this line in Description.txt after the lesson block: `📝 Do the free test (20 questions): https://arminenglish.github.io/N/`, the same link in Comment.txt, and "Do the 20 question test, the link is below" at the end of the video. If the site cannot be reached or pushed, publish the lesson without the link and say so in the report. Never collect names, e-mails or other data on that site, and never show the name of the other GitHub account there.

## Checks before publishing (all must pass, or publish nothing)
- Length 8:00 to 11:00, audio and video streams the same length, no silent stretch over 8 seconds.
- The mp4 must stay under 95 MB (GitHub refuses 100 MB). Expect about 85 MB for 10 minutes; if it is larger, raise the crf value in ep.py by 2. The full render can take longer than one command may run, so start it in the background and wait for it.
- Script: correct English, right level, quiz answers right, captions match the voice text.
- Every looked-at frame is clean. Names that a voice may misread are respelled in the `say` line of tts.py.

## Title rule (from the market research of 27 December 2026; replaces the titles in PLAN.md, which only give the topic)
`<what happens, 3 to 6 words, true to the story>! <one emoji> Slow English Story: <topic> | A1 English Course #N`, at most 90 characters. Example: "This Isn't My Suitcase! 🧳 Slow English Story: Countries | A1 English Course #1". The end `| A1 English Course #N` must stay exactly like that. Never promise something that does not happen. Translated titles follow the same idea. The title in videos/titles.json, if there is one for the episode, wins while the video is private.

## Publishing
1. Copy the mp4, jpg, srt, Translations.txt, Description.txt and Comment.txt files to videos/, the sources (script.txt, ep.py, mix.py, thumb.py, tr.txt) to episodes/NN, and changed engine files to engine/. Commit and push to main.
2. Media links: https://raw.githubusercontent.com/hassiktircidden/armin-stories/main/videos/FILE (check for HTTP 200).
3. Date: the first day after the latest date in videos/schedule.json, never a day in the past, never two on one day, never the same episode twice. Hour: 16:00 Istanbul for the first 10 videos; after that use the channel's own data. Add `"Armin_A1_NN": "YYYY-MM-DDT16:00:00+03:00"` to videos/schedule.json and push BEFORE the upload.
4. The upload is PRIVATE and happens at once, so that YouTube can process full quality early. Metricool createScheduledPost: network youtube, time 5 minutes from now, autoPublish true, privacy **private**, category EDUCATION, madeForKids false, title by the title rule below, videoThumbnailUrl set, up to 10 tags. Description: 2 to 3 sentence hook, what you learn, chapters (first 0:00, each at least 10 seconds), a question, 5 hashtags. Do not use privacy public.
   Wait until getScheduledPosts shows PUBLISHED with a YouTube id. Then start the workflow: `gh api -X POST repos/hassiktircidden/armin-stories/actions/workflows/youtube-texts.yml/dispatches -f ref=main`, wait, read its log. It must say `scheduled for ...` with the right time, 6 subtitles and 5 titles. This was tested with episode 1 on 27 December 2026.
   If the log shows an error, start it once more. It also runs by itself at about 07:37, 12:37, 16:07, 16:37 and 20:37 Istanbul and repairs what is missing. If the video is still not scheduled, say so clearly at the top of the report.
5. Set the row in PLAN.md to `planned YYYY-MM-DD` and push.

## Report (to the owner, in Turkish, short and honest)
Title, YouTube link (private until its hour, he can watch it when signed in to the channel) and link to the video file, planned date and hour, whether subtitles and translated titles were added to the videos already live, whether the channel's comment was posted under the last live video (the owner can pin it by hand), views of earlier videos, problems. Say clearly that nobody has listened to the sound yet. If something failed, say what, and that nothing was published. If the repository is over 3 GB, say so.

No Shorts: the owner decided on 27 December 2026 that this is a channel for long lessons only. Do not make Shorts or suggest them again.
Promotion reminder: in the first report after 6 lessons are public, remind the owner once that he wanted to promote the channel, and suggest honest posts that he shares himself, as the channel's owner, in forums and groups that allow it. Prepare nothing and publish nothing for this before he says yes. Never fake reviews, invented users or bought views.

## Subtitles and translated titles (automatic, no computer needed)
The GitHub Actions workflow "YouTube subtitles and titles" (engine/youtube_texts.py) runs every day about 07:37, 12:37, 16:07, 16:37 and 20:37 Istanbul. It gives each private video its publishing time from videos/schedule.json. For each video whose title ends with `A1 English Course #N`, it uploads videos/Armin_A1_NN_*.srt and the texts in videos/Armin_A1_NN_Translations.txt. So the file names and the title formula must stay exactly like episode 1.
It also keeps one public playlist per level ("A1 English Course with Slow Stories | Step by Step") and adds each episode once it is public.
In each run, read the log of the last workflow run (gh api repos/hassiktircidden/armin-stories/actions/...). If it says LOGIN FAILED, tell the owner that the YouTube key must be renewed. Never print, read or ask for the keys.

## How the channel is doing (part of the report, from Metricool analytics, network youtube)
Fields: YTEV01 subscribers, YTEV02 views, YTEV05/06 gained and lost, YTVV05/06/07/08/09/11/17 per video (url, views, watch minutes, average view duration, likes, comments, title), YTDP01/02 countries, YTTS01/02 traffic sources.
- Every day, 3 to 5 lines: subscribers and change since yesterday, views of the last videos, average view duration as a share of the video length (goal about 30%), one honest sentence on what it means. Few views in the first weeks are normal; say when there is too little data to judge.
- Every Sunday, a longer part: best and weakest video and the likely reason, countries, where viewers come from, and 1 or 2 concrete changes for the next week. Apply them to the next episodes and write them under "Lessons learned" at the end of this file.
- After 10 published videos: a full, blunt review. Is it worth going on like this? Check the language decision (viewer countries), the publishing hour, the episode length, and whether one video a day is right.
- The owner wants the truth, not praise. Never invent a number: if a value is missing or late, say so. Click-through rate and the retention curve are not available here, only in YouTube Studio.

## Lessons learned
Market research, 27 December 2026 (184 similar videos, 1,166 comments; the sample favours successful videos, so these are hints, not proof):
- Titles that show a problem in a story do far better than titles that start with "Learn ...". Everyday family and home situations are the strongest subjects (a thief in the house, a stomach ache, the first day at school).
- Viewers praise slow, clear speech and stories that touch them. Give every episode one honest emotional moment, not only jokes.
- They mock continuity mistakes (things that appear or vanish, a voice that does not fit the age) and videos that look carelessly AI-made. Check hands, props and people from shot to shot.
- Covers in the search results: nearly all successful ones carry SLOW ENGLISH in big letters, a level badge, one strong feeling on a big face, and often two people in conflict. From episode 2 on, our cover has: "SLOW ENGLISH", the A1 badge, a hook of 2 to 4 words, and a big face with a clear emotion, if the story allows it with a second person. Leave out the grammar box. Check it at 320x180: everything must still be readable, and nothing important in the bottom right corner, where YouTube puts the length.
- Our weak side is the picture: rivals use detailed 3D looks, ours is flat and simple. Improve a little in every episode: soft shadows and light on people and rooms, more objects in the backgrounds, varied poses (sit, walk, point, hold, turn; not always standing with the elbows out), more close-ups of faces in emotional moments. Signs and labels must not be cut off or covered. Keep Armin recognisable.
- Our strong sides, keep them: a real A1 level (most rivals are A2), an adult main character, a planned order of topics, coloured grammar words in the captions, quiz, no continuity mistakes.
- Second, deeper study on 27 December 2026: 15,943 comments under 95 videos of 70 channels, many of them for adults. What people say most: slow and clear speech lets me understand; I understand but cannot speak; more like this, next part; "Day 1 done, who is with me?"; my test score; useful for real life, work and travel; the story touched me. Complaints: too fast, music or sound effects too loud, wrong sentences, careless AI pictures.
- So: music stays far under the voice and is silent in the speaking and test parts, no sharp sound effects (many listen with headphones). Every English sentence is checked twice: viewers find each mistake.
- Learners who gave their age (83 people): 7 under 13, 26 from 13 to 17, 15 from 18 to 29, 15 from 30 to 49, 20 over 50. Many want English for a job, for travel or to live abroad.
- Countries named most: India, Brazil, Bangladesh, Uzbekistan, Indonesia, Algeria, Vietnam, Somalia, Morocco, Myanmar, Egypt, Iran. Check with our own viewer countries after 10 videos whether Hindi, Bengali, Vietnamese or Russian subtitles should be added.
- They ask for a "repeat after me" part with pauses, and for what happens next. See the lesson shape above. Leave a real open question for the next episode.
- Longer videos (over 8 minutes, often compilations) get more views in the recent sample. The owner chose about 10 minutes per episode and does NOT want compilations. Do not make them or suggest them again.
- Do not copy characters, stories or titles of other channels.
- engine/research.py with the workflow "Market research (read only)" repeats this. Run it on the first Sunday of each month, delete the run log afterwards, and never publish commenters' names.
