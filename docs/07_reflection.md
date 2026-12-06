# Reflection (400-600 words)

## From first prompt to launch

I did the whole TSIS in one evening, on 6 December 2026, with Claude as my vibe-coding platform. My first prompt was not "make me a website" but "what are the requirements". The assistant turned the slides and the submission guide into a list of what is checked and asked me four questions about content, GitHub, the tester and the review. That was useful, because the requirements, privacy table and design were written before any code, so the implementation prompt could point to real files instead of a vague wish.

The first usable output was already close to the final site: one page, eight sections, three languages from one dictionary, a sticky header with KK / RU / EN. What changed after it was mostly invisible to a visitor but important for quality. The placeholder GitHub links were replaced, a Content-Security-Policy was added after test T-18 failed, the switcher code was simplified, and ten review findings were sorted into accepted, corrected and rejected. The biggest content change came from the review: the privacy text said "no cookies", but my free host adds its own security cookie. I would not have noticed that myself, and it would have been a false claim on my own site.

## What I verified

I did not want to trust the AI's words about its own work, so every stage ended with a real run. The Playwright script checks all twelve acceptance criteria plus links, metadata, console errors and security; it went from 17/18 to 20/20 over four runs, and the outputs are saved. A separate script compares the keys of the three languages, and I made sure it really fails on a broken copy. On the live site I checked HTTPS, the redirect from http, the security headers and the three languages in my browser. A friend tested the site on his phone and found no problems; he confirmed that the language is kept after reopening. I also caught small AI mistakes along the way: it reported 78 translation keys when there were 65, and twice it told me to issue an SSL certificate that InfinityFree does not allow for free subdomains.

The review agent was also not always right. It suggested changing my name order, removing the word "accountability" from my plans and making the header static on mobile, which would break my own acceptance criterion. I kept what I meant and corrected those suggestions instead of applying them blindly.

## Remaining limitations

- I do not speak Kazakh well. The Kazakh text was translated by AI and fixed after the AI review, but no Kazakh speaker has checked it yet.
- Without JavaScript only the English text is shown.
- The free host adds a browser check, a cookie and sometimes `?i=1` to the URL, and it can be slow or briefly unavailable.
- The course list and "3rd year" are tied to this semester and will need updates.
- The supervision checkpoints were self-reviews, not meetings with the teacher.

## Next improvement

First, ask a Kazakh-speaking classmate to read the whole Kazakh version and fix it by hand. Then add language names to the KK / RU / EN buttons for screen readers, and add a short section with finished projects and links once they are safe to publish, for example the maptA repository after the Open Source course ends.
