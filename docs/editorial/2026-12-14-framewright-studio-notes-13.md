# Two Frames to Spare

SEO title: Two Frames to Spare | Framewright Studio Notes 13
Slug: framewright-two-frames-to-spare-weekly-13
Meta description: Two identical cuts hid a missing piece of footage. Here’s how I test whether an edit can survive a revision and whether a room tone loop gives itself away.
Excerpt: I moved a cut by two frames and found out which version of my timeline I could still edit. Then a listener caught a seam I could measure in a fraction of a second.
Collection: Framewright Studio Notes
Content type: video-production-field-notes
Language: en
Primary topic tags: framewright, video-editing, ai-assisted-filmmaking, sound-editing, post-production
Additional tags for Book Readiness Radar: edit-handles, timeline-round-trip, room-tone, blind-listening, gesture-continuity, two-route-methods
Cover file: studio-notes-13-cover.png
Cover alt: Two amber frames glow beneath a metal film gate on a charcoal editing bench. A teal filmstrip crosses the image above a silver waveform. The cover reads Two Frames to Spare and Framewright Studio Notes 13.

Framewright Studio Notes 13 · 14 December 2026 · Weekly edition

I had two copies of an eight-second sequence. I could put either one on screen and get exactly the same picture. I checked every frame. All 192 matched.

Then I asked for the kind of tiny revision I make all the time. Could the next shot come in a little earlier?

Only one copy could give me the pictures I needed.

## Where the missing pictures went

For [Your Timeline Opens, but Can You Still Edit It?](https://youtu.be/ea3nMJWPqbo), I used three lossless clips at 24 frames per second. One timeline pointed to the full recordings. The other used copies trimmed to the exact portions visible in the edit. I saved and reopened the timelines in OpenTimelineIO, checked the file paths and ranges, and compared the decoded pictures.

The first comparison was almost too reassuring. It told me that I could play yesterday’s edit.

I moved the cut from frame 132 to frame 130. Editors call this a roll. The outgoing shot gets shorter, the incoming shot gets longer, and the rest of the sequence stays put. With the originals, only frames 130 and 131 changed. With the trimmed copies, the incoming shot already started at the first picture in the file. The two earlier pictures were gone.

Those unused pictures are called handles. They’re easy to throw away when disk space is tight. I care about them most when a gesture has to land against a line of dialogue. Two frames at this speed buy me about 83 milliseconds. Sometimes that’s all I want to try.

If you’re handing an edit to someone else, pick one cut they’ll probably want to move. Give them a copy of the project and ask them to move it in both directions. Check that they can see fresh pictures on either side. A frozen frame can keep the duration looking perfectly respectable.

I tested a native OpenTimelineIO round trip. I’d repeat the exercise in the receiving editor before promising the same result there.

## The hand I missed

In the first cut of that very film, I drew a hand reaching for a button. The hand looked wrong. It took a review of the drawings to catch it.

For the second cut I used separate reference drawings for the approach and the moment of contact. The useful comparison was to put the two poses side by side and follow the thumb, finger joints and wrist. A frame comparison can faithfully confirm that I’ve delivered the same bad hand twice.

That distinction matters as I give more of the checking to software. This week I used a local TONFELD agent to pull eight frames and a contact sheet from each of two edits of another film, [Glass Transit](https://youtu.be/zIWyQFYYhXs). I can ask for specific frames and get them together for inspection. I still have to decide which movement to look at. For a hand reaching forward, I’d rather see the last instant before contact and the first instant after it than eight evenly spaced samples.

## A cut you can hear

For [Can You Hear the Cut?](https://youtu.be/t32NzqnOzD4), I took four seconds of synthetic ventilation noise and deliberately picked endpoints that would clash. I made two six-second examples at the same measured loudness. B joined the ends directly. A overlapped them for 100 milliseconds, fading one down as the other came up along equal-power curves.

In a blind comparison, one listener picked out the join in B. I checked the size of the jump between adjacent audio samples at the seam. The hard cut gave me 0.36725. With the overlap it fell to 0.00251, close to the ordinary step of 0.00243 in that recording.

That’s a useful check on a click. It tells me very little about what happens when someone pauses halfway through a sentence and the same faint rattle comes round for the fourth time.

The overlap leaves a 3.9-second cycle. Before I use it in *Recovery*, I want to hear it run under the whole exchange, especially the silences. If I can predict the next rattle, I’ll look for a longer stretch of sound.

## What I’d keep

When an AI assistant helps me prepare a handoff, I want one small revision included in the instructions. Move this cut. Show me these two poses. Let the room run through this pause.

You can do all three in an ordinary editor. Start with the moment you’re most likely to change tomorrow. That’s where I’d spend the disk space.
