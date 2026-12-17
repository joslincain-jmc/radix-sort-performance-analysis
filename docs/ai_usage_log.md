# AI Usage Log

## Instructions

All team members are responsible for documenting their AI usage throughout the project.

Create a new entry whenever AI is used for project-related assistance, including research, planning, coding, debugging, mathematical analysis, documentation, or presentation preparation.

Record the exact prompt rather than summarizing it.


## Wendy Barrientos Final AI Reflection

## AI Usage Entry Template

**Entry Number:** 1

**Team Member:** Wendy Barrientos

**Date:** 12-15-2026

**Time and Time Zone:** 10:56pm EST

**AI Tool:** ChatGPT 

**AI Model:** GPT-6.2

**Exact Prompt:** Verify that the algorithms sort correctly without modifying the original list

**Purpose of AI Usage:** To verify the correctness of Merge Sort and Quick Sort

**Summary of AI Response:** ChatGPT provided different test cases and explained how to compare the sorting results against Python's built-in sorted function. 

**How the Response Was Used:** 9 test cases were implemented for both sorting algorithm 

**How the Response Was Verified:** They were executed in Google Colab and all 18 correctness test passed

**Errors or Limitations Identified:** Even though that all test passed, it does not grantee correctness for all possible input

**What Was Learned:** How to test sorting algorithms for correctness while ensuring that the original input remains the same


**Entry Number:** 2

**Team Member:** Wendy Barrientos

**Date:** 12-15-2026

**Time and Time Zone:** 10:56pm EST

**AI Tool:** ChatGPT 

**AI Model:** GPT-6.2

**Exact Prompt:** Explain the differences of Merge Sort and Quick Sort time complexity

**Purpose of AI Usage:** To understand the time complexity of Merge Sort and Quick Sort

**Summary of AI Response:** ChatGPT explained the best case, average case and worse case time complexities of both algorithms, and also included the application of the Master Theorem to Merge Sort

**How the Response Was Used:** The explanation provided were used to developed the complexity analysis and theoretical comparison sections of the notebook

**How the Response Was Verified:** By applying the Master theorem to Merge Sort and examining how pivot selection and partitioning affect the best, average and worse case of Quick Sort 

**Errors or Limitations Identified:** N/A

**What Was Learned:** How recursive division, merging, pivot selection and partitioning affect both algorithm's time complexity. 






## Final AI Reflection
AI assisted my learning throughout the semester and this project by explaining how certain algorithms work through step-by-step explanation and examples, especially when I was confused about how a certain answer was obtained (ex: Dynamic Programming). Although many AI generated responses were correct, some explanations left me even more confused, so I turned to YouTube videos which helped me understand the subjects better. I also used AI to generate practice problems to reinforce my understanding. Overall, I will continue to use AI as a learning tool while independently verifying its responses and seeking other learning resources, such as textbooks or videos.

---




## Joslin Cain AI Log Entries

- Entry Number: 1
- Team Member: Joslin Cain
- Date: 11/30/26
- Time and Time Zone: 5:03pm EST
- AI Tool: ChatGPT
- Model: GPT-6.2

- Exact Prompt: Create an outline for the following assignment in my CPS 3440 Course: Pick any algorithms learned in this course or elsewhere and apply them to a real-world use case; implement them; test them; analyze them with computational analysis learned in this class. The graduate students must pick an algorithm with open issues and apply computational learning theory for the analysis.

- Purpose: To develop a structured project outline that satisfies the assignment requirements and divides responsibilities.

- How the Output Was Used:  The outline was used to review the organization of the project and the distribution of responsibilities among team members.

- How the Output Was Verified:  The proposed outline was compared against the professor's assignment requirements and the completed project components.

- Errors or Limitations Identified: The proposed outline required adaptation to the undergraduate assignment requirements, available datasets, and project scope.

- What Was Learned:  How to structure a collaborative algorithm analysis project by separating implementation, testing, real-world application, and computational analysis.


- Entry Number 2
- Team Member: Joslin Cain
- Date: 11/30
- Time and Time Zone: 5:30pm EST
- AI Tool: ChatGPT
- Model: GPT-6.2

- Exact Prompt: how should my group and i structure our git repo to work independently without interfering with each others work?

- Purpose: To establish an organized Git workflow that allows each team member to work independently.

- How the Output Was Used: Separate branches were created for Radix Sort, comparison algorithms, dataset processing, and performance analysis. The repository was organized into directories for algorithms, benchmarks, datasets, notebooks, documentation, tests, and results.

- How the Output Was Verified: Git commands were executed locally, branches were pushed to GitHub, and the individual branches were successfully merged into the performance-analysis branch.

- Errors or Limitations Identified: Branches still required coordination because the performance analysis depended on code developed by other members.

- What Was Learned: How to create and manage branches, resolve project dependencies, and integrate contributions using Git and GitHub.


- Entry Number: 3
- Team Member: Joslin Cain
- Date: 12/2
- Time and Time Zone: 3:00pm EST
- AI Tool: ChatGPT
- Model: GPT-6.2

- Exact Prompt: how should i structure my performance analysis notebook?

- Purpose: To establish a clear structure for the computational analysis portion of the project.

- How the Output Was Used: The notebook was organized into research objectives, theoretical analysis, mathematical modeling, experimental methodology, correctness testing, performance experiments, observations, limitations, and conclusions.

- How the Output Was Verified: The notebook structure was reviewed against the assignment requirements and the objectives of the performance analysis.

- Errors or Limitations Identified: Some sections required reorganization to reduce repetitive code and unnecessary notebook cells.

- What Was Learned: How to structure a computational experiment so that its methodology, results, and conclusions are clearly documented.


- Entry Number: 4
- Team Member: Joslin Cain
- Date: 12/3
- Time and Time Zone: 11:34am EST
- AI Tool: ChatGPT
- Model: GPT-6.2

- Exact Prompt: what research questions should i investigate for radix sort?

- Purpose: To identify meaningful research questions for evaluating Radix Sort's computational performance.

- How the Output Was Used: Research questions were developed around input size, radix base, integer range, digit passes, performance relative to comparison-based algorithms, and the relationship between theoretical and experimental results.

- How the Output Was Verified: Each research question was evaluated based on whether it could be investigated through mathematical analysis or measurable experiments.

- Errors or Limitations Identified: The research questions needed to be narrowed to fit the available computational resources and project timeline.

- What Was Learned: How to develop measurable research questions and connect theoretical algorithm complexity to experimental performance.

- Entry Number: 5
- Team Member: Joslin Cain
- Date: 12/8/26
- Time and Time Zone: 1:04pm EST
- AI Tool: ChatGPT
- Model: GPT-6.2

- Exact Prompt: what experiments will adequately compare radix sort, merge sort and quick sort?

- Purpose: To develop a consistent experimental methodology for comparing the performance of the three sorting algorithms.

- How the Output Was Used: Experiments were conducted using different input sizes, integer ranges, input distributions, and a real-world IPv4 dataset. Runtime and memory usage were measured, and radix base optimization was investigated separately.

- How the Output Was Verified: Experiments were executed locally using identical input data for each algorithm, five trials per benchmark configuration, and Python's built-in sorting function to verify correctness.

- Errors or Limitations Identified: Runtime measurements were affected by system activity, Python implementation overhead, and hardware limitations. Experimental results do not establish universal performance guarantees.

- What Was Learned: How to design fair algorithm comparisons, control experimental variables, measure computational performance, and evaluate theoretical complexity using experimental data.


- Entry Number: 6
- Team Member: Joslin Cain
- Date: 12/15/26
- Time and Time Zone: 7:21pm EST
- AI Tool: ChatGPT
- Model: GPT-6.2

- Exact Prompt: Review the notebook for inconsistencies between the experimental results, observations, and final conclusions

- Purpose: Verify the accuracy and consistency of the reported experimental results before finalizing the performance analysis notebook.

- How The Output Was Used: The average speedup achieved through radix base optimization was initially reported as 2.46×.

- How the Output Was Verified: The mean was independently calculated using the 16 experimental speedup values, producing a result of 2.435616, which rounds to 2.44×.

- Errors or Limitations Identified: Corrected the reported average speedup from 2.46× to 2.44× throughout the notebook. No experimental data or benchmark results were modified.

- What Was Learned: This reinforced the importance of independently verifying numerical claims generated with AI assistance. Even small discrepancies can affect the accuracy and credibility of a computational analysis. AI can assist with interpreting results, but I am responsible for validating the final conclusions against the actual experimental data.

## Final AI Reflection

Throughout the semester, I used AI to help me understand concepts I struggled with in class, generate practice problems, and prepare for exams. I found it especially helpful when learning algorithms because I could ask follow-up questions and work through problems at my own pace.

For this project, AI helped me organize my ideas, develop research questions, design experiments, and debug my code. I also became more comfortable using GitHub and working in the terminal. However, AI was not always correct, and there were times when it overcomplicated simple tasks or provided inaccurate calculations. I verified its responses by running the code myself, reviewing the results, and applying what I learned in class.

Overall, AI was a helpful learning tool throughout the semester. I found that I benefited the most when I used it to understand concepts rather than simply get answers. In future projects, I would continue using AI while making sure I understand the code, verify the information provided, and document my usage throughout the project instead of waiting until the end.




## Entry Template

- Team Member:
- Date:
- Time and Time Zone:
- AI Tool:
- Model:
- Exact Prompt:
- Purpose:
- How the Output Was Used:
- How the Output Was Verified:
- Errors or Limitations Identified:
- What Was Learned:



## Final AI Reflection

Each team member should reflect on their AI usage throughout the semester and project.

Consider the following questions:

- How did AI assist your learning?
- Were AI-generated responses consistently correct?
- How did you verify AI-generated information?
- Did AI improve or hinder your understanding?
- What mistakes or limitations did you encounter?
- How would you use AI differently in future projects?# AI Usage Log

All team members must document their AI usage.
