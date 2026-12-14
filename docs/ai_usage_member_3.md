# AI Usage Documentation

**Team Member:** Ashay Buchanan

**Role:** Member 3 – Dataset Preparation and Real-World Application

**Project Period:** November 30 – December 14, 2026

**Time Zone:** Eastern Standard Time (EST)

**AI Tool:** ChatGPT

## Introduction

Throughout the project, I primarily used AI for project planning, Python implementation, debugging, and technical explanations. I approached each section individually by identifying its requirements, working through the implementation with AI assistance, testing the code in Google Colab, and reviewing the results before progressing to the next section. I also used AI to assist with interpreting findings and documenting results.

The following entries document my AI usage throughout the project period. Prompt wording is reconstructed where necessary, and individual timestamps are unavailable.

---

## Entry 1 — Project Planning

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2 (earlier sessions unconfirmed)

**Prompt:**

Okay, so based on the project outline and my responsibilities as Member 3, what exactly do I need to do? I want to break everything down into sections and work through each section individually.

**Purpose of AI Usage:**

To organize my assigned responsibilities and establish a structured approach to completing the project.

**Summary of AI Response:**

Provided guidance on organizing the dataset preparation, synthetic dataset generation, and real-world application sections.

**How the Response Was Used:**

I reviewed my assigned responsibilities, organized the necessary tasks, and established a section-by-section workflow for implementation, testing, and documentation.

**How the Response Was Verified:**

I compared the suggested tasks with the group project outline and my assigned responsibilities.

**Errors or Limitations Identified:**

The suggested workflow needed to account for the existing repository structure and the responsibilities of other team members.

**What Was Learned:**

Breaking a larger project into smaller, manageable sections allows for a more organized development and testing process.

---

## Entry 2 — Real-World Problem and Application

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

So for the first section, how exactly does Radix Sort apply to IPv4 routing data? What do I need to include in this section, and how should I set up my notebook?

**Purpose of AI Usage:**

To understand the practical application of Radix Sort and establish the requirements for the first section of my notebook.

**Summary of AI Response:**

Explained how IPv4 addresses can be represented as nonnegative integers and organized using Radix Sort. Also provided guidance on initializing the notebook and importing the necessary modules.

**How the Response Was Used:**

I established the real-world problem, organized the first section of my notebook, and initialized the project environment in Google Colab with AI assistance.

**How the Response Was Verified:**

I successfully cloned the project repository and executed the required imports in Google Colab.

**Errors or Limitations Identified:**

Sorting IPv4 addresses alone does not perform network routing. The application focuses on organizing routing data for further analysis.

**What Was Learned:**

IPv4 addresses can be represented as 32-bit integers, making them suitable for integer-based sorting algorithms such as Radix Sort.

---

## Entry 3 — Dataset Selection

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

Now for the dataset, where can I get actual IPv4 routing data that we can use for this project? How would I download it and load it into Google Colab using Python?

**Purpose of AI Usage:**

To identify a reliable dataset suitable for evaluating Radix Sort and obtain assistance with the dataset loading process.

**Summary of AI Response:**

Recommended the CAIDA RouteViews Prefix-to-AS dataset and provided Python code for downloading, loading, and examining the compressed dataset.

**How the Response Was Used:**

I accessed the dataset source, downloaded the selected dataset into my Google Colab environment, and examined its structure and characteristics with AI assistance.

**How the Response Was Verified:**

I confirmed that the dataset was successfully downloaded and processed. The results showed 1,028,580 valid records with zero invalid records.

**Errors or Limitations Identified:**

The selected dataset represents a single routing snapshot rather than changes in routing information over time.

**What Was Learned:**

Real-world datasets must be examined for their structure, format, validity, and suitability before being used in algorithm analysis.

---

## Entry 4 — Exploratory Data Analysis

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

Okay, now that I have the dataset, what exactly should I be looking at for the exploratory data analysis? Can you assist me with the Python code for the statistics and graphs?

**Purpose of AI Usage:**

To obtain coding assistance for examining the dataset's characteristics, numerical distributions, and overall quality.

**Summary of AI Response:**

Provided Python code and guidance for using Pandas and Matplotlib to examine dataset statistics, identify duplicate sorting keys, check for missing values, and create visualizations.

**How the Response Was Used:**

I conducted exploratory data analysis in Google Colab with AI coding assistance, examined the statistical results, and generated visualizations to better understand the dataset.

**How the Response Was Verified:**

I executed the analysis code, reviewed the statistical outputs, confirmed that there were no missing values, and examined the generated graphs.

**Errors or Limitations Identified:**

Different network prefixes can share the same IPv4 sorting key. Additionally, the numerical distribution of the dataset is uneven.

**What Was Learned:**

Exploratory data analysis helps identify important dataset characteristics that should be considered before implementing and evaluating sorting algorithms.

---

## Entry 5 — Data Preprocessing

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

For the preprocessing portion, how do I convert the IP addresses into integers so they can be sorted? I also need to make sure the original information is preserved. Can you help me with the functions needed for that?

**Purpose of AI Usage:**

To obtain coding assistance with implementing data preprocessing functions and preparing the dataset for algorithm evaluation.

**Summary of AI Response:**

Provided Python implementations for IPv4 address conversion, dataset validation, record sampling, sorting key extraction, and record reconstruction.

**How the Response Was Used:**

I incorporated the preprocessing functions into the project, prepared the dataset for sorting, and conducted validation tests in Google Colab with AI assistance.

**How the Response Was Verified:**

I tested IP address conversion, integer ranges, reproducible sampling, and record reconstruction using a sample of 10,000 records. All validation tests passed.

**Errors or Limitations Identified:**

Duplicate sorting keys required careful handling to ensure that the original routing records and their associated information were preserved during reconstruction.

**What Was Learned:**

Data preprocessing is essential for ensuring that information is correctly formatted for sorting without losing important details from the original dataset.

---

## Entry 6 — Synthetic Dataset Generation

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

For the synthetic datasets, we need different sizes, numerical ranges, and distributions based on the technical specifications. How should I implement the generator in Python, and how can I test that all the configurations work correctly?

**Purpose of AI Usage:**

To obtain coding assistance with implementing a reusable synthetic dataset generator based on the project's technical requirements.

**Summary of AI Response:**

Provided Python code for generating random, sorted, reverse-sorted, and duplicate-heavy datasets, along with validation tests for different configurations.

**How the Response Was Used:**

I incorporated the generator into the project repository and tested different dataset sizes, numerical ranges, and distributions in Google Colab with AI assistance.

**How the Response Was Verified:**

I tested all 64 dataset configurations and verified their sizes, numerical ranges, ordering, and distribution characteristics. All validation tests passed.

**Errors or Limitations Identified:**

Synthetic datasets provide controlled testing conditions but do not necessarily represent the complexity of real-world data.

**What Was Learned:**

Generating datasets with different characteristics allows sorting algorithms to be evaluated under controlled and reproducible conditions.

---

## Entry 7 — Real-World Sorting Application

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

My group members have their sorting algorithms on separate branches. How do I access their code without interfering with their work? I need to test all three algorithms on my dataset and apply Radix Sort to the full dataset.

**Purpose of AI Usage:**

To obtain coding assistance with integrating the sorting algorithms, implementing correctness tests, and applying Radix Sort to the complete dataset.

**Summary of AI Response:**

Provided guidance and Python code for accessing the sorting implementations from their respective GitHub branches, testing the algorithms, and reconstructing the sorted routing records.

**How the Response Was Used:**

I integrated the existing sorting implementations into my notebook with AI assistance, tested each algorithm using the same dataset sample, and applied Radix Sort to the complete dataset.

**How the Response Was Verified:**

I compared the results of Radix Sort, Merge Sort, and Quick Sort against Python's built-in sorting function using 10,000 records. I also successfully applied Radix Sort to all 1,028,580 records and verified the resulting order and dataset size.

**Errors or Limitations Identified:**

The sorting implementations were located on separate GitHub branches, requiring temporary integration methods. These references will need to be updated following the final project integration.

**What Was Learned:**

Testing sorting algorithms against a trusted reference implementation helps establish correctness. Using identical input data also provides a consistent foundation for algorithm comparison.

---

## Entry 8 — Practical Significance

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

Now that I've tested the algorithms and sorted the full dataset, what do these results actually mean in terms of the real-world application? How can I explain why Radix Sort is suitable for this type of data?

**Purpose of AI Usage:**

To better understand the relationship between the algorithm's theoretical characteristics and its practical application.

**Summary of AI Response:**

Explained the advantages of applying Radix Sort to fixed-width integer data and provided assistance with interpreting and documenting the results.

**How the Response Was Used:**

I reviewed my sorting results and used AI assistance to explain the practical significance of organizing large IPv4 routing datasets using Radix Sort.

**How the Response Was Verified:**

I compared the explanations with the algorithm's theoretical properties and the results obtained from sorting the complete dataset in Google Colab.

**Errors or Limitations Identified:**

Successful sorting establishes correctness but does not independently demonstrate that Radix Sort is faster than other sorting algorithms without performance benchmarking.

**What Was Learned:**

The suitability of a sorting algorithm depends on the characteristics of the input data, the algorithm's computational properties, and the requirements of the application.

---

## Entry 9 — Dataset Limitations

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

What limitations should I include based on the dataset I'm using and the results I've gotten so far? I want to make sure I'm not making claims that go beyond what I actually tested.

**Purpose of AI Usage:**

To identify relevant limitations and ensure that the findings were presented within the appropriate scope.

**Summary of AI Response:**

Provided guidance on identifying limitations related to the dataset's single routing snapshot, IPv4-only coverage, uneven numerical distribution, and selected sorting key.

**How the Response Was Used:**

I reviewed the characteristics of my dataset and documented the limitations of the real-world application with AI assistance.

**How the Response Was Verified:**

I compared the identified limitations with the dataset source, exploratory data analysis results, and preprocessing implementation.

**Errors or Limitations Identified:**

The findings are specific to the selected dataset and cannot necessarily be generalized to all network routing datasets or sorting applications.

**What Was Learned:**

Recognizing the limitations of a dataset is important when interpreting experimental results and drawing conclusions about an algorithm's practical application.

---

## Entry 10 — Conclusion

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Prompt:**

Okay, so now that I've completed the implementation and testing, what are the main points I should include in my conclusion? I want it to summarize my actual results without being unnecessarily long.

**Purpose of AI Usage:**

To obtain assistance with summarizing the findings and connecting the results to the objectives of my assigned responsibilities.

**Summary of AI Response:**

Provided assistance with organizing and drafting the conclusion based on the completed dataset preparation, synthetic dataset generation, and real-world sorting tests.

**How the Response Was Used:**

I reviewed the results obtained throughout my notebook and used AI assistance to summarize my findings and the successful completion of my assigned tasks.

**How the Response Was Verified:**

I compared the conclusion with the actual results obtained from my implementation and validation tests in Google Colab.

**Errors or Limitations Identified:**

The conclusion needed to remain within the scope of my assigned responsibilities and avoid making unsupported claims about algorithm performance.

**What Was Learned:**

A technical conclusion should be supported by actual experimental results and clearly distinguish verified findings from assumptions.

---

## Entry 11 — Reviewing and Interpreting Results

**Team Member:** Ashay Buchanan

**Date Range:** November 30 – December 14, 2026

**Time and Time Zone:** EST

**AI Tool:** ChatGPT

**AI Model:** GPT-6.2

**Frequency:** Approximately six - seven times throughout the development process.

**Representative Prompt:**

Here's a screenshot of the results I got after running the code. Can you look at this and explain exactly what it means? Is this what I should be getting before I move on to the next section?

**Purpose of AI Usage:**

To better understand specific portions of the code and the results obtained throughout the implementation.

**Summary of AI Response:**

Reviewed the screenshots provided, explained the outputs and relevant portions of the code, and provided guidance on whether the results were consistent with the expected behavior.

**How the Response Was Used:**

At approximately two or three points throughout the project, I uploaded screenshots of my Google Colab results and asked AI to explain specific outputs or portions of the code. I used these explanations to better understand my results and determine whether additional testing or adjustments were necessary before moving forward.

**How the Response Was Verified:**

I compared the explanations with my actual Google Colab outputs, expected results, and validation tests.

**Errors or Limitations Identified:**

AI interpretations depend on the information provided. A screenshot may not contain enough context to fully evaluate an implementation, making additional testing and examination necessary.

**What Was Learned:**

Successfully executing code is only one part of the development process. Understanding what the code does, what the results represent, and why those results are correct is equally important.

---

## Final AI Reflection

Throughout this project, I primarily used AI as a resource for coding assistance, technical guidance, and troubleshooting. I approached my assigned responsibilities section by section, identifying what needed to be accomplished, working through the implementation with AI assistance, testing the code, and reviewing the results before moving forward.

Using AI allowed me to work through different aspects of the project, including data preprocessing, synthetic dataset generation, exploratory data analysis, and the practical application of sorting algorithms. It also helped me better understand how IPv4 addresses can be represented numerically and why Radix Sort is suitable for this type of data.

An important part of my development process was testing and verifying the implementation. I validated all 64 synthetic dataset configurations, compared the results of three sorting algorithms against Python's built-in sorting function, and successfully applied Radix Sort to all 1,028,580 records in the selected dataset.

Throughout the project, I also used AI to clarify portions of the code and interpret results that I wanted to understand better. Sharing screenshots of my outputs allowed me to ask more specific questions about the implementation and its results.

AI responses are not guaranteed to be correct or appropriate for every project. I needed to consider the project requirements, repository structure, existing sorting implementations, and actual experimental results when applying its suggestions. AI also assisted me with interpreting my findings and organizing the written portions of my notebook.

This project reinforced the importance of data preparation, reproducibility, testing, and technical documentation. In future projects, I would continue using AI for coding assistance and technical explanations while maintaining a more detailed record of my prompts and verifying its responses throughout the development process.
