# Armin's English Stories: production guide

YouTube channel: Armin's English Stories (@ArminsEnglishStories). Metricool brand id 9296421, time zone Europe/Istanbul.
One episode per day, in the order of PLAN.md. This repo is PUBLIC: never add personal data, textbooks or textbook names.

## What every episode must be
- Global audience. Everything on screen, title and description in English. Subtitles in English, Turkish, Spanish, Portuguese, Arabic, Indonesian. Title and description translated into the last five.
- Original story. Do not copy text from any book, film or other channel, and no known characters. Never name a textbook.
- 5 to 6 minutes, about 520 to 620 words at the level in PLAN.md, short sentences, slow voice (speeds in tts.py stay as they are; the owner likes the voices).
- The problem starts in the first 10 seconds. A real goal, a deadline or a secret, at least one setback, and a surprise near the end.
- At most 5 speaking characters. Armin is the main one. 6 to 8 key words plus the grammar target, repeated naturally, not as a list.
- NO TEMPLATE STORIES. Read the scripts of the last episodes first. Change the place, the kind of problem, the structure and the ending. YouTube may refuse to pay for repetitive, mass-produced videos, and viewers get bored. Do not repeat "Armin asks person after person the same question".
- Each episode works alone. World so far: Armin is Turkish, 24, a new teacher. Rosa (Argentina) is the head teacher, and a clown on Sundays. Yuki (Japan) is a student. Adam (Poland) is a cook. Ana (Brazil) works at the airport information desk.
- End: quiz with 3 questions (4 second countdown each), a question for the comments, a teaser for the next episode.

## Steps
1. `bash engine/new.sh NN`, then work in /home/claude/work/NN. It holds a copy of the last episode.
2. Write script.txt. `#n` scene, `@shot` or `@shot:Name` (close-up), `!1.5` extra pause, `Speaker: text`. Speakers and voices are in tts.py (V); add new ones there and in rig.py (K).
3. `python3 tts.py` makes voice.wav and tl.json (about 3 minutes).
4. Rewrite ep.py for the new story: SH (shots, cast, camera), inserts, props, quiz Q, splash, clock or other tension device. New backgrounds go in bg.py. ep.py finds lines with tt('text'), so update every tt() call. Do the same in mix.py and thumb.py.
5. Draw stills with `python3 ep.py s SECONDS...`, one for every shot and every key moment. LOOK at them all. Fix cropped heads, covered faces, text overlaps, wrong props, missing glyphs.
6. `python3 mix.py`, then `bash build.sh Armin_A1_NN_Title_Words.mp4`. Look at 8 or more frames from the finished file.
7. thumb.py: 2 or 3 word hook, big level tag, no spoiler. 1280x720 jpg. Look at it.
8. tr.txt (one translation per tl.json segment), for tr, es, pt, ar and id, then `python3 subs.py Armin_A1_NN`. Also write Armin_A1_NN_Translations.txt (translated title, at most 100 characters, and description per language) in the format of videos/Armin_A1_01_Translations.txt.

9. Write Armin_A1_NN_Comment.txt, the channel's own comment under the video, in English at the episode's level, at most 4 short lines: one easy question that viewers can answer with the grammar of the episode, one honest invitation to subscribe, one teaser for the next episode. New wording every time, no links, no begging, no invented numbers. The workflow posts it once after the video is public. YouTube offers programs no way to pin it.

## Checks before publishing (all must pass, or publish nothing)
- Length 4:30 to 7:00, audio and video streams the same length, no silent stretch over 8 seconds.
- Script: correct English, right level, quiz answers right, captions match the voice text.
- Every looked-at frame is clean. Names that a voice may misread are respelled in the `say` line of tts.py.

## Publishing
1. Copy the mp4, jpg, srt, Translations.txt and Comment.txt files to videos/, the sources (script.txt, ep.py, mix.py, thumb.py, tr.txt) to episodes/NN, and changed engine files to engine/. Commit and push to main.
2. Media links: https://raw.githubusercontent.com/hassiktircidden/armin-stories/main/videos/FILE (check for HTTP 200).
3. Date: the first day after the latest date in videos/schedule.json, never a day in the past, never two on one day, never the same episode twice. Hour: 16:00 Istanbul for the first 10 videos; after that use the channel's own data. Add `"Armin_A1_NN": "YYYY-MM-DDT16:00:00+03:00"` to videos/schedule.json and push BEFORE the upload.
4. The upload is PRIVATE and happens at once, so that YouTube can process full quality early. Metricool createScheduledPost: network youtube, time 5 minutes from now, autoPublish true, privacy **private**, category EDUCATION, madeForKids false, title from PLAN.md (formula exactly as in episode 1), videoThumbnailUrl set, up to 10 tags. Description: 2 to 3 sentence hook, what you learn, chapters (first 0:00, each at least 10 seconds), a question, 5 hashtags. Do not use privacy public.
   Wait until getScheduledPosts shows PUBLISHED with a YouTube id. Then start the workflow: `gh api -X POST repos/hassiktircidden/armin-stories/actions/workflows/youtube-texts.yml/dispatches -f ref=main`, wait, read its log. It must say `scheduled for ...` with the right time, 6 subtitles and 5 titles. This was tested with episode 1 on 27 December 2026.
   If the log shows an error, start it once more. It also runs by itself at about 07:37, 12:37, 16:07, 16:37 and 20:37 Istanbul and repairs what is missing. If the video is still not scheduled, say so clearly at the top of the report.
5. Set the row in PLAN.md to `planned YYYY-MM-DD` and push.

## Report (to the owner, in Turkish, short and honest)
Title, YouTube link (private until its hour, he can watch it when signed in to the channel) and link to the video file, planned date and hour, whether subtitles and translated titles were added to the videos already live, whether the channel's comment was posted under the last live video (the owner can pin it by hand), views of earlier videos, problems. Say clearly that nobody has listened to the sound yet. If something failed, say what, and that nothing was published. If the repository is over 3 GB, say so.

## Subtitles and translated titles (automatic, no computer needed)
The GitHub Actions workflow "YouTube subtitles and titles" (engine/youtube_texts.py) runs every day about 07:37, 12:37, 16:07, 16:37 and 20:37 Istanbul. It gives each private video its publishing time from videos/schedule.json. For each video whose title contains `A1 English #N`, it uploads videos/Armin_A1_NN_*.srt and the texts in videos/Armin_A1_NN_Translations.txt. So the file names and the title formula must stay exactly like episode 1.
In each run, read the log of the last workflow run (gh api repos/hassiktircidden/armin-stories/actions/...). If it says LOGIN FAILED, tell the owner that the YouTube key must be renewed. Never print, read or ask for the keys.

## How the channel is doing (part of the report, from Metricool analytics, network youtube)
Fields: YTEV01 subscribers, YTEV02 views, YTEV05/06 gained and lost, YTVV05/06/07/08/09/11/17 per video (url, views, watch minutes, average view duration, likes, comments, title), YTDP01/02 countries, YTTS01/02 traffic sources.
- Every day, 3 to 5 lines: subscribers and change since yesterday, views of the last videos, average view duration as a share of the video length (goal about 30%), one honest sentence on what it means. Few views in the first weeks are normal; say when there is too little data to judge.
- Every Sunday, a longer part: best and weakest video and the likely reason, countries, where viewers come from, and 1 or 2 concrete changes for the next week. Apply them to the next episodes and write them under "Lessons learned" at the end of this file.
- After 10 published videos: a full, blunt review. Is it worth going on like this? Check the language decision (viewer countries), the publishing hour, the episode length, and whether one video a day is right.
- The owner wants the truth, not praise. Never invent a number: if a value is missing or late, say so. Click-through rate and the retention curve are not available here, only in YouTube Studio.

## Lessons learned
(none yet)
