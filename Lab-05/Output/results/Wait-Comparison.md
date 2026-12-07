# Lab-05: Implicit vs Explicit Wait (observed behaviour)

Test page: `https://the-internet.herokuapp.com/dynamic_loading/2`. After clicking **Start**, the text "Hello World!" (`id="finish"`) is added to the page after about 5 seconds. Both tests used a 10-second timeout, each in its own browser so the two waits never mixed.

| | Implicit wait | Explicit wait |
|---|---|---|
| Set with | `driver.implicitly_wait(10)` | `WebDriverWait(driver, 10).until(...)` |
| Applies to | every `find_element` call on that driver | only the one place it is written |
| Waits for | the element to **exist** in the page | a chosen **condition** (here: visible) |
| Observed time | 5.06 s | 5.51 s |

**Observations**

- Neither wait used the full 10 seconds. Both returned as soon as the element was ready, about 5 seconds after Start was clicked.
- The explicit wait was about 0.45 s slower. `WebDriverWait` checks its condition every 0.5 s by default, so it can notice the element up to half a second late. The implicit wait is retried inside the browser driver and noticed it sooner.
- In Task 1, an implicit wait would not have been enough. The "Will enable 5 seconds" button exists from the start and is only disabled, so an implicit wait finds it immediately. Only the explicit wait with `element_to_be_clickable` waited for it to become usable.

**Conclusion:** the implicit wait is a simple global setting that only covers "element not found yet". The explicit wait takes more code but can wait for the exact state a test needs (visible, clickable, text changed), so it is the more reliable choice for dynamic pages. The two should not be mixed in the same test, because their timeouts can add up unpredictably.
