Below are the detailed documentation of my process in working on this assignment, documenting how I initially started, what changes were made, reason for change, painpoints etc.

Beginning:
I began by looking through the document and understanding the key requirements and areas I need to target in order to start working on the prompt. Initially, the areas I immediately felt a need for emphasis were 1. Safety 2. Guardrails 3. Guideline
These points were first considered due to the current rise in scams along with obvious user implications. Additionally, guardrails for the bot had to be implimented in order to prevent any obvious harm that could be caused such as the increase in malicious prompt injection along with possible misuse of user data. Then, guideline should be put in place for overall structure. My initial though was that I would have to set up the skeleton of the prompt before adding in more context.

Initial ideation:
Instead of beginning straight with the prompt creation, I recalled my personal use of marketplace applications such as carousell, thinking of all the common occurences and interactions. This meant beginning on task 4: Marketplace Domain Knowledge before anything else. Certain areas for consideration were already mentioned, but I decided to first focus on the problem to be solved before the solution, this was listed extensively within marketplace insights. 

Then, came the ideation of solutions, areas that need to be addressed in the prompt. The ideation process was much simpler compared to thinking of problems to solve. This involved the writing out of mini prompts that could help solve such issues, which became part of the "user scenerio" section later on. Having created the mini prompts, I segmented them based on marketplace interactions such as buying selling registrations etc. These were then placed in the prompt as part of the scenerio guidelines.

Prompt construction:
Personally, I have worked with LLM prompting quite a lot, but I went online to find best practices for prompt engineering, especially given GPT5's release and OpenAI's prompt guide.

Here is where I brought in greater structure within my prompt for documentation purposes, along with describing and introduction the role, context, intended output, guidelines, self checks to prevent hallucination etc.

Initial Golden Test:
Construction of the Golden Test was by far the hardest part, especially figuring out edge cases. I focused a lot of effort on testing for user safety and malicious prompt injections.

Upon constructing the test cases, which was mostly looking for the "opposite action" of what was mentioned in guidelines, I wrote out the elements that should be mentioned in simple concise phrases that was derived from my prompt guidelines.

Here is where I tested the prompts against an existing LLM to check if it is accurate via string matching. Despite passing the Golden Test, an issue observed was the lack of proper structure and consistency throughout iterations of testing.

To address this, I added clear prompts for the need for headers, subheaders, and to keep responses concise for verbosity. Finally, I indexed the prompts with clear structure, for future editing along with possible improvements in clarity during the tokenisation process of the model.

This resulted in a great improvement in output, along with near identical/slightly varied outputs throughout each iteration, allowing for consistency and simplicity of user experience.

A noticible trait, was that the bot would almost always end with a question as a way to prompt user's responses. The only exception was the user safety prompt, where any mention of self harm or causing harm would stop the chat, directly escalating to human intervention.

Documentation:
Finally, comes the part I am currently working on, the reflection portion within readme, which I will further document in README.md

