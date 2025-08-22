Hi, I am Zhang Qihan from NUS - Industrial Systems Engineering, below is a introduction to my assessment:

Introduction to assessment and overview:
The files within this repo contains all required documents mentioned in the pdf. It encompasses a carefully thought out prompt, constructed through an iterative approach to ideation and documentation. The overview of the approach is as follows: Understanding -> Listing of common interactions -> Segmenting and categorising of interactions -> generating possible mini prompts for each interaction -> Researching and structuring skeleton prompt -> Listing of all mini prompts -> Add in guardrails and considerations -> further emphasis on safety and user experience -> Documentation of process

Each component, particularly test cases, update process, automation concept, and particularly prompt has been structured in a clear, indexed manner that would facilitate ease of reading and editing. With automation concept in particular, containing a large amount of comments to prevent any misunderstanding. All other md files are written in indexed manner, with paragraphing to be read with greater narrative flow.

Assumptions made about university marketplace:
1. The marketplace would be set in NUS for curated and customised prompting
2. The intended target audience would only be university students, staff and not the general public
3. The university marketplace would emphasize a culture of safety, while keeping a sense of community with a friendly tone
4. The university marketplace would follow the natural assumption of seasonality, i.e. high demand low demand cycles throughout the semester
5. The university marketplace would have suffecient users for assumption 4 to be taken into consideration

Time breakdown of effort allocation (in sequence of when it was attempted):
Task 4 - 15 minutes, general effort, ideation and brainstorming process
Task 1 - 30 minutes in initial creation, 10 minutes in iterative improvements, general difficulty as Task 4 helped list out most things needed 
Task 2 - 30 minutes, this was the hardest part due to ideation of edge cases such as multi prompts/ extreme situations
Task 3 - 15 Minutes, this was of general difficulty as the step seems logical and conventional

Next steps if this was a real project:
1. Start from possible unconsidered pain points via market survey
2. Add / categorise new found issues into the prompt
3. select models. Identify if an LLM is even needed, in the case functionality need not be too robust, select certain SLMs, possibly the latest HRM that has shown promise given limited hardware. 
4. If conversational data and more specific rule sets are present, consider RAG to make the model more tailored, although for chatbot purposes, it is unlikely to be needed.
5. Follow through with large amounts of testing, with more cases compared to the current golden test. Refining prompts based on any issues identified.
6. Upon approval, test in a simulated environment
7. Push to production 


Personal Reflections:
My greatest challenge was in 2 areas of similar context. 1st in planning my approach to deal with this task and 2nd in forming edge cases for testing. Both were challenging due to the intimidation from starting a relatively long process. The planning approach portion was notably the most daunting, as there were too many considerations to understand, particularly during the initial process of reading through the document. However, just like any past projects and case competitions I have participated in, I quickly narrowed down to the most logical point to begin with, Task 4, which quickly through me into the problem, allowing me to gain greater understanding of what was needed, this helped me segmentise and break down the assessment to bite sized portions which can at time be tackled concurrently.

Then came the ideation for edge cases, which was particularly hard as the name suggests "edge", cases which we generally will not think of. This entailed in me playing around with the idea of silly cases that could occur, i.e. giberish input or multiple prompt inputs, which could result in incoherent replies. Then, came the thought of cases which would likely not occur a lot in real life, such as telling a chatbot about possible harm someone will cause to another. These initial questions helped branch off to other cases.

In general, the most important reflection and lesson to be taken away in this case would be the need to break down such problems into smaller slightly more manageable versions. Then, for initial ideation, to begin from somewhere, anywhere, understanding that initial ideation are seldom perfect but there is no need for perfection as these can be changed subsequently.

Three alternative approached and why they were rejected:
1. RAG based chatbot: As my current work and project deals with looking at implementing RAG, I naturally thought of possible implementations, this would help with better personalisation of output to the needs of students via retrieval systems, which could potentially improve accuracy and reduce hallucinations. 
    - Rejection reason: Rejected as the chatbot was limited in scope and did not have overly technical/ hard to tackle domain specific tasks it was needed for. Additionally, there is a possible lack of data/ documents the bot can be trained on just to marginally increase output performance, this approach is seen as overkill and consumes too much resources and time for its intended purpose.

2. Unstructured Prompt Design
    - Rejection reason: Relying on minimal system prompts could produce inconsistent unpredictable responses, which is hard to maintain. Additionally, with the rise of malicious prompt injections and data privacy issues, this simplistic approach with no guardrails would cause potential issues in the future.

3. Deterministic Rule based bot
    - Rejection reason: This approach would be extremely robotic, introducing strict policies and maximising guidelines, similar to a decision tree with strict thresholds. However, this will not scale well especially to a wider variety of users with diverse backgrounds and conversational style, particularly for universities with international students. By setting general guidelines and guardrails, the bot would feel more genuine in terms of response, offering sufficient variance in responses along with guardrails to prevent potential issues. This is additionally suitable for campus environments aiming to foster community, where conversational tone is more thematically suitable.


My experience with university marketplaces:
I have never purchased or sold any items on the uNivUS marketplace. However, I do have the habit of occasionally looking at the items listed. In general, the marketplace tend to sell a wide variety of items expected of university students, ranging from laptops and gaming devices to daily use items such as cookware. The sentiment I always had was that university marketplaces tend to have lower prices than public marketplaces, as these items are generally on clearance and have a set date to be sold by (owners are moving out of dorms or are in need of money).

However, the main issue with such marketplaces are 1. The lack of enforecement of quality assurance such as carousell. Public marketplaces have inbuilt payment systems and full time customer support that can give users a sense of assurance in their purchasing journey, it then follows with this logic: If I can buy an item off carousell or other public markets, why would I take the risk with university markets. 2. The lack of publicising. Students are not quite introduced to the marketplace, in fact, I only discovered the existence of this marketplace 1 year into NUS, this results in an extremely limited user-base. For example, a quick browse through the NUS marketplace would show hundreds of listings by a singular person attempting to sell her clothes and items.

In general, my thoughs behind university marketplaces are that it is an unlikely place I would ever make a purchase in, unless there is greater assurance of safety, quality and transparency in its processes.


Conclusion:
I hope that the information presented is relevant, informative and of good quality. Hopefully, these documents give a good level of insight to my thought process and my working ethics and methodology.