# What the Poster Saved

SEO title: Video Autoplay vs. a Poster on Mobile | Framewright Studio Notes 14
Slug: framewright-what-the-poster-saved-weekly-14
Meta description: I cut initial data by 91% on a mobile game page. A phone test revealed where the wait went, what barely changed and why I still needed a screen recording.
Excerpt: The game link was ready before the poster appeared. Then I watched the recording and found a white flash in every take.
Collection: Framewright Studio Notes
Content type: video-production-field-notes
Language: en
Primary topic tags: framewright, mobile-video, web-performance, video-production
Additional tags for Book Readiness Radar: poster-frame, autoplay, delivery-testing, failure-recovery, evidence-limits, two-route-methods
Cover file: studio-notes-14-cover.png
Cover alt: A strip of film curls beneath a phone showing an amber desert and a play symbol. The cover reads What the Poster Saved and Framewright Studio Notes 14.

Framewright Studio Notes 14 · 28 December 2026 · Weekly edition

I had a wonderful number for a headline. I’d cut the data sent to a phone by 91%. Then I looked at the button I actually wanted people to press.

Four milliseconds.

That was the difference between the two versions of the page in my test of when a tap could reach the game link. I could get a much bigger difference by loading the same version twice.

[Watch the phone test and the white flash on YouTube](https://youtu.be/5t_wIcpYdA0)

## Two reasons to visit the same page

QuadLab is a game. On the way in, you can watch a little demonstration or go straight to the game. As the person making the video, I rather like the idea that everyone gets to see it. As someone who has already played the game, I know exactly which button I’d go for.

I made two local copies of the page. Both had the same still image, the poster, and the same muted loop. One started fetching the movie automatically. The other waited for a tap on Play. The game link worked independently of the movie.

I started with a mobile viewport in Chromium on my computer. I could check which files the browser requested before I touched anything. It also gave me a tempting number for the wait after pressing Play. The first frame took about half a second.

Then I plugged in a Moto G15.

## Where the wait went

I served both pages to the phone over USB. I limited them to a shared one megabit per second and added 150 milliseconds to each response. That gave me a repeatable constraint. I have no idea what reception is like on your commute.

I alternated the two versions for six fresh loads, three apiece. For the first five seconds I left the screen alone. The server sent 359,674 bytes of response bodies with autoplay and 31,186 with the poster waiting for a tap. The difference was exactly the size of the loop.

The poster appeared 112 milliseconds earlier by the median. The median time to the first successful check of the game link was 357 milliseconds with autoplay and 353 without. That check asks whether a tap at a particular spot would reach the link. A person still has to see it, decide to play and wait for the game itself to load.

And the person who wanted to see the movie? On the phone, that first frame took 655 milliseconds after the tap. I’d given visitors a choice about spending the data. I’d also moved a wait to the precise moment someone had expressed an interest in watching my work.

## The frame I missed in the numbers

All six screen recordings had a white flash. You can have a perfectly respectable time to first frame and still make a rotten entrance.

On another copy I kept the poster over the player until the video had advanced past 0.35 seconds. The flash disappeared in two follow-up recordings. So did the beginning of the action underneath the poster.

That’s an editing decision. Imagine a close-up of a hand dropping a key. Hold the still too long and the viewer sees a closed fist, then a key already on the floor. The page looks smoother and the shot makes less sense.

For a loop like this I’d put the still next to the first uncovered frame and ask what happened between them. If the answer is the whole reason for the shot, I’d change the opening before adopting that fix.

## Break the movie once

My favourite part of the test was making the video file unavailable. The poster stayed up. I could still open the game.

If you’re putting a film on a page this week, try that on a private copy. Write down what someone came to do. Give them a way to do it with the movie missing. Restore the file, record the screen on a phone and watch the transition once at normal speed. Then step through the frames around the tap.

I kept the tap-to-play version as my preference for this local experiment. The live game stayed as it was. For a page where the film itself is the destination, I’d start with a different question. What does the viewer see in the first half-second after saying yes?
