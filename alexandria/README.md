<!-- nav -->
<p><a href="../README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/playa-dark.svg"><img alt="Playa" src="../nav/playa-light.svg" height="36"></picture></a><a href="../courseworld/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/courseworld-dark.svg"><img alt="Courseworld" src="../nav/courseworld-light.svg" height="36"></picture></a><a href="#alexandria"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/alexandria-on-dark.svg"><img alt="Alexandria (this page)" src="../nav/alexandria-on-light.svg" height="36"></picture></a><a href="../hypatia/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/hypatia-dark.svg"><img alt="Hypatia" src="../nav/hypatia-light.svg" height="36"></picture></a><a href="../agents/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/agents-dark.svg"><img alt="Agents" src="../nav/agents-light.svg" height="36"></picture></a><a href="../recipes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/recipes-dark.svg"><img alt="Recipes" src="../nav/recipes-light.svg" height="36"></picture></a><a href="../mouseion/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/mouseion-dark.svg"><img alt="Mouseion" src="../nav/mouseion-light.svg" height="36"></picture></a></p>
<!-- /nav -->

# Alexandria

The media archive. Everything Playa downloads, records or transcribes is stored here.

![A YouTube video in the archive](images/youtube-item.webp)

## yt-dlp stack

| Step | Tool |
|---|---|
| Video and audio from YouTube, TikTok, Instagram, SoundCloud, Bandcamp | [yt-dlp](https://github.com/yt-dlp/yt-dlp), with [Deno](https://deno.com) |
| Photo posts | [gallery-dl](https://github.com/mikf/gallery-dl) |
| Remux, audio copies, smaller renditions | FFmpeg |
| Transcripts | Whisper large-v3-turbo on MLX |

Downloads resume, back off on rate limits and skip what is already archived. The original file is kept as the master, and the site's metadata is kept beside it.

### Best quality

YouTube offers different streams to different viewers, so the best one has to be unlocked before it can be chosen:

```sh
yt-dlp --cookies-from-browser chrome \
       --js-runtimes deno \
       --extractor-args "youtube:player_client=default" \
       -f "bestvideo+bestaudio/best" --merge-output-format mp4 URL
```

1. **Chrome cookies** sign yt-dlp in with the account already open in Chrome. With YouTube Premium, that adds the higher-bitrate "1080p Premium" stream.
2. **Deno** runs the JavaScript challenges in YouTube's player. Without a JavaScript runtime, some formats are missing.
3. **Default player clients** are the ones that list the Premium formats.
4. **Separate streams:** YouTube serves its best video and best audio apart, so both are downloaded and FFmpeg merges them without re-encoding.
5. **Check:** the formats are listed again with no cookies. If the downloaded stream is missing from that list, the item is marked as enhanced bitrate.

Signing in is a choice for each download. If Safari can't play the original, a playable copy is made and the original stays untouched.

## Lecture Capture pipeline

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../diagrams/leccap-dark.svg">
  <img alt="From a Lecture Capture course page through the download queue and lecture prep to Courseworld" src="../diagrams/leccap-light.svg" width="100%">
</picture>

The slide timeline compares each slide thumbnail with every page of the lecture's PDF, so the PDF can turn its pages with the video. A thumbnail that matches no page is left unmatched.

**Credit:** the pipeline is based on [aditya-singhvi/leccap-downloads](https://github.com/aditya-singhvi/leccap-downloads), a script for downloading University of Michigan lecture recordings. Playa follows its route from course page to recording list to MP4, rewritten as a service.

## Transcription

Recordings without captions can go through a persistent Whisper queue that can be paused and reordered. Every word keeps its start and end time, which is how a [cited answer](../hypatia/README.md) can play the exact moment.

## The name

Named after the Library of Alexandria, the ancient library that set out to collect every book in the world.
