# Prompting Fundamentals

## 1. What Is Prompt Engineering?

Prompt engineering is the process of designing, structuring, and improving instructions given to an AI system to guide it toward a useful and relevant response.

A prompt is more than a question. It can include instructions, context, examples, constraints, and a desired output format.

Prompt engineering helps users communicate their goals more clearly to AI systems.

### Why Does It Matter?

AI systems generate responses based on the information and instructions available to them. When a prompt is unclear, incomplete, or ambiguous, the response may not match the user's actual needs.

Effective prompting helps:

- **Improve relevance:** Guide the AI toward the intended task.
- **Improve clarity:** Reduce ambiguity in instructions.
- **Control output:** Specify the format, tone, length, or structure.
- **Provide context:** Give the AI information needed to understand the situation.
- **Support complex tasks:** Break larger tasks into manageable instructions.
- **Improve consistency:** Use structured instructions and repeatable workflows.

### What Can Prompt Engineering Be Used For?

| Application | Example |
|---|---|
| Software Development | Generate code, explain concepts, debug errors, and create tests. |
| Research | Explore topics, summarize information, and compare sources. |
| Education | Explain lessons, create practice exercises, and provide feedback. |
| Content Creation | Draft articles, organize ideas, and adapt content for different audiences. |
| Productivity | Organize tasks, create plans, and automate repeatable workflows. |
| AI Workflows | Connect multiple instructions and tasks into a structured process. |

### Important Principle

Prompt engineering does not guarantee that an AI response will be correct. A well-written prompt can improve the quality and usefulness of an output, but the result still needs to be evaluated and verified.

The goal is not simply to write longer prompts. The goal is to provide the right information and instructions for the task. Consistent responses are not necessarily correct responses. Important outputs should still be checked against reliable information and relevant requirements.

## 2. The Anatomy of an Effective Prompt

An effective prompt contains instructions that help an AI understand what the user wants, the information needed to complete the task, and how the result should be presented.

### Core Components

| Component | Purpose | Example |
|---|---|---|
| Role | Establishes the perspective or expertise the AI should adopt. | "Act as a programming tutor." |
| Task | Defines what the AI needs to accomplish. | "Explain how a Python loop works." |
| Context | Provides background information relevant to the task. | "I am a beginner learning Python." |
| Constraints | Sets boundaries or requirements. | "Use simple language and avoid advanced terminology." |
| Output Format | Specifies how the response should be organized. | "Present the explanation in numbered steps." |
| Examples | Demonstrates the expected style or structure. | "Follow this example when formatting your answer..." |

**Important Note About Role Prompting:**

Assigning a role helps establish the desired perspective and response style, but it does not guarantee that the AI possesses the expertise or accuracy associated with that role.

### Example: Weak Prompt vs. Improved Prompt

**Weak Prompt:**

"Explain Python loops."

This prompt identifies the topic but does not specify the learner's background, the expected depth, or the desired format.

**Improved Prompt:**

"You are a programming tutor helping a beginner learn Python. Explain how `for` loops work using simple language. Include one practical code example, explain each line, and provide two short practice questions. Avoid advanced terminology."

### Why Is the Improved Prompt More Effective?

- **Role:** Establishes a teaching perspective.
- **Task:** Clearly identifies what needs to be explained.
- **Context:** Identifies the learner as a beginner.
- **Constraints:** Requests simple language and avoids advanced terminology.
- **Output Format:** Specifies an explanation, code example, and practice questions.

### Important Principle

A prompt does not need to contain every component. The appropriate structure depends on the complexity of the task.

For a simple factual question, a short prompt may be sufficient. For a complex task, additional context, constraints, examples, and output requirements can help guide the response.

## 3. Writing Clear Instructions

Clear instructions tell an AI exactly what it needs to accomplish. They reduce ambiguity and help the AI understand the expected result.

### 3.1 Specificity

Specific instructions define the task more precisely than general instructions.

**Vague:**

"Make me a website."

**Specific:**

"Create a responsive personal portfolio website using HTML, CSS, and JavaScript. Include Home, About, Skills, Projects, and Contact sections. Use a cream, ink, and orchid-pink color palette."

The specific prompt provides a clearer task, technology requirements, sections, and design direction.

### 3.2 Actionable Verbs

Use verbs that clearly describe the expected action.

Examples:

| Vague wording | More actionable wording |
|---|---|
| Help me with this code. | Identify and explain the error in this code. |
| Tell me about this topic. | Explain the topic and provide two examples. |
| Make this better. | Rewrite this paragraph for clarity while preserving its meaning. |
| Look at this data. | Identify trends and summarize the three most important findings. |

Useful action verbs include:

- Explain
- Compare
- Analyze
- Summarize
- Generate
- Identify
- Evaluate
- Rewrite
- Organize
- Debug

### 3.3 Avoid Ambiguity

Ambiguity happens when an instruction has multiple possible interpretations.

For example:

"Make the report short."

The word "short" is subjective. One person might consider three paragraphs short, while another might expect three sentences.

A clearer instruction would be:

"Summarize the report in three paragraphs, with no more than five sentences per paragraph."

### 3.4 Define the Expected Result

Tell the AI what a successful result should contain.

For example:

"Explain binary search to a beginner. Include:
1. A simple definition.
2. A step-by-step example.
3. A Python implementation.
4. Two practice questions."

This gives the AI a concrete structure to follow.

### 3.5 Break Complex Tasks into Smaller Steps

Large tasks can contain several requirements. Organizing them into smaller steps makes the instructions easier to follow and the result easier to evaluate.

**Less structured:**

"Build a student dashboard with subjects, assignments, a study planner, and progress tracking."

**More structured:**

"Help me plan a student productivity dashboard.

Complete these steps:
1. Identify the main features.
2. Define the purpose of each feature.
3. Suggest a component structure.
4. Recommend how the components should share data.
5. Present the result as a development plan.

Do not write the code yet."

### Important Principle

Clear prompting is not about using complicated vocabulary or writing extremely long instructions.

It is about making the task, expectations, and requirements understandable.

A useful rule is:

**If an instruction can reasonably be interpreted in different ways, make it more specific.**

### 3.6 Scope Control

Scope control defines the boundaries of a task by specifying what the AI should modify and what it should preserve.

This is especially important in software development, where broad instructions may cause an AI coding assistant to make unnecessary changes.

**Example:**

Vague instruction:
"Improve my dashboard."

Scoped instruction:
"Improve the dashboard's visual design by adjusting spacing, typography, and card alignment. Preserve the existing functionality, component logic, and data handling."

**Important Principle:**

A good instruction should define not only what needs to change but also what must remain unchanged.

## 4. Constraints and Output Formats

Constraints and output formats help control the boundaries and presentation of an AI-generated response.

### 4.1 What Are Constraints?

Constraints are rules, limitations, or requirements that guide how an AI should complete a task.

They help prevent unnecessary content, reduce ambiguity, and keep the response aligned with the user's expectations.

**Examples of constraints:**

- Use beginner-friendly language.
- Do not modify existing program functionality.
- Use Python instead of JavaScript.
- Keep the explanation under 300 words.
- Do not introduce additional libraries.
- Preserve the original meaning of the text.

**Requirements vs. Constraints**

Requirements describe what the AI must accomplish or include.

Constraints describe the rules, limitations, or boundaries the AI must follow while completing the task.

For example:

- **Requirement:** Add a study-history feature to the StudySync dashboard.
- **Constraint:** Do not modify the existing assignment-management functionality.

**Important Principle:**

Requirements define the expected result, while constraints define the conditions under which the result must be achieved.

### 4.2 Types of Constraints

| Type | Purpose | Example |
|---|---|---|
| Length | Controls response size. | "Use no more than 200 words." |
| Technical | Defines technical requirements. | "Use Python 3 and no external libraries." |
| Scope | Limits what can be changed or included. | "Modify only the CSS files." |
| Style | Controls language and tone. | "Use a professional but beginner-friendly tone." |
| Content | Specifies what to include or exclude. | "Include examples but exclude advanced theory." |
| Functional | Preserves or requires specific behavior. | "Keep the existing login functionality working." |

### 4.3 What Is an Output Format?

An output format specifies how the AI should organize and present its response.

Without a specified format, the AI may choose a structure that is difficult for the user to read, compare, or reuse.

**Common output formats:**

| Format | Best Used For |
|---|---|
| Bullet points | Lists of ideas or key information |
| Numbered steps | Instructions and procedures |
| Tables | Comparisons and organized data |
| Code blocks | Programming examples |
| JSON | Structured machine-readable information |
| Markdown | Documentation and technical notes |
| Paragraphs | Explanations and discussions |

### 4.4 Choosing the Right Output Format

The format should match the purpose of the task.

**Example 1: Learning**

Prompt:
"Explain the difference between arrays and linked lists. Present the comparison in a table and include a simple example."

Expected format: Comparison table and example.

**Example 2: Software Development**

Prompt:
"Review this Python function. Present your findings in three sections: Issues, Suggested Improvements, and Revised Code."

Expected format: Organized technical review.

**Example 3: Structured Data**

Prompt:
"Organize these task details into JSON with the fields `title`, `description`, `priority`, and `status`."

Expected format: JSON.

### 4.5 Constraints and Output Formats Work Together

Constraints define the rules the AI must follow, while output formats define how the result should be presented.

For example:

"Explain how a database works to a beginner. Use simple language, keep the explanation under 250 words, and organize the answer into three numbered sections."

In this prompt:

- Task: Explain how a database works.
- Context: The audience is a beginner.
- Constraints: Use simple language and stay under 250 words.
- Output Format: Three numbered sections.

### Important Principle

Constraints and output formats should make responses more useful, not unnecessarily restrictive.

Use only the requirements that matter to the task.

## 5. Weak vs. Strong Prompts in Real-World Scenarios

Understanding prompt engineering requires more than memorizing prompt components. It also involves recognizing how to apply them to different tasks.

The following examples demonstrate how vague instructions can be improved through clearer tasks, relevant context, constraints, and output requirements.

### 5.1 Software Development

**Weak Prompt:**

"Fix my code."

**Why It Is Weak:**

- Does not identify the programming language.
- Does not describe the expected behavior.
- Does not provide the error or unexpected result.
- Does not explain what parts of the code should be preserved.

**Strong Prompt:**

"Act as a programming mentor. I am learning C and having trouble with a function that calculates the average of an array.

Review the code I provide and identify why the calculated average is incorrect.

Requirements:
- Explain the cause of the problem.
- Show the corrected function.
- Explain the changes in beginner-friendly language.
- Do not rewrite unrelated parts of the program.

Present the result in three sections: Problem, Explanation, and Corrected Code."

**Why It Is Stronger:**

It establishes the programming context, defines the task, provides boundaries, and specifies the expected response structure.

### 5.2 Research and Information Gathering

**Weak Prompt:**

"Research artificial intelligence."

**Why It Is Weak:**

- The topic is too broad.
- It does not identify the research purpose.
- It does not specify the intended audience.
- It does not establish source or citation requirements.

**Strong Prompt:**

"Act as a research assistant. I am a first-year Computer Science student preparing an introductory report about artificial intelligence.

Explain the following:
1. What artificial intelligence is.
2. Its major applications.
3. Its benefits and limitations.

Requirements:
- Use credible and relevant sources.
- Include citations for factual claims.
- Distinguish established facts from interpretations.
- Use language appropriate for an introductory college report.

Organize the response using headings for each topic."

**Why It Is Stronger:**

It defines the research scope, identifies the audience, establishes source expectations, and specifies the organization of the response.

### 5.3 Content Creation

**Weak Prompt:**

"Write a post about studying."

**Why It Is Weak:**

- Does not identify the intended audience.
- Does not specify the purpose of the post.
- Does not establish a tone.
- Does not define the desired length or format.

**Strong Prompt:**

"Act as an educational content writer. Create a social media post encouraging college students to develop consistent study habits.

Requirements:
- Use an encouraging and relatable tone.
- Include three practical study tips.
- Avoid overly formal language.
- Keep the post under 150 words.
- End with a short call to action.

Present the result as a ready-to-publish social media caption."

**Why It Is Stronger:**

It identifies the audience, purpose, tone, content requirements, length, and final format.

### 5.4 General Lessons

Across these examples, stronger prompts share several characteristics:

- They define the task clearly.
- They provide relevant context.
- They establish necessary constraints.
- They specify the expected output.
- They avoid unnecessary or unrelated instructions.

However, a longer prompt is not automatically a better prompt. The objective is to include enough information to complete the task effectively without adding irrelevant details.

### Important Principle

Prompt quality depends on how well the instructions communicate the user's actual goal.

A strong prompt is not simply detailed. It is relevant, specific, understandable, and appropriate for the task.

## 6. Prompt Engineering Checklist

A prompt engineering checklist is a practical tool for reviewing prompts before submitting them to an AI system.

It helps identify missing information, unclear instructions, and unnecessary requirements.

### 6.1 The Checklist

Before submitting a prompt, evaluate the following:

| Component | Questions to Ask |
|---|---|
| Role | Have I established the perspective or role the AI should adopt, if necessary? |
| Task | Have I clearly explained what I want the AI to accomplish? |
| Context | Have I provided the background information needed for the task? |
| Constraints | Have I specified important rules, limitations, or boundaries? |
| Output Format | Have I explained how I want the response presented? |
| Examples | Would an example help demonstrate the expected result? |
| Scope | Have I identified what should and should not be changed? |
| Validation | Have I explained how the result should be checked or evaluated? |

### 6.2 Common Prompt Problems

| Problem | Why It Matters | Improvement |
|---|---|---|
| Vague instructions | The AI may interpret the task differently than intended. | Use specific action verbs and requirements. |
| Missing context | The AI may lack information needed to complete the task. | Provide relevant background information. |
| Unclear constraints | The AI may make unwanted changes or include unnecessary content. | Define boundaries explicitly. |
| Missing output format | The response may be difficult to understand or reuse. | Specify the expected structure. |
| Overly complicated prompts | Irrelevant instructions can make the main objective harder to identify. | Remove unnecessary details. |
| Missing validation criteria | The result may not meet the user's expectations. | Define what a successful result should contain. |

### 6.3 Reusable Prompt Structure

The following template can be adapted to different tasks.

**Role:**
Who should the AI act as?

**Context:**
What background information does the AI need?

**Task:**
What should the AI accomplish?

**Requirements:**
What must be included?

**Constraints:**
What limitations or boundaries must be followed?

**Output Format:**
How should the result be presented?

**Validation:**
How should the result be evaluated?

### 6.4 Final Review

Before submitting a prompt, ask:

1. Can the AI understand the main objective?
2. Does it have enough relevant context?
3. Are the instructions specific and actionable?
4. Are important boundaries established?
5. Is the expected output clear?
6. Can I determine whether the result is successful?

### Important Principle

A checklist does not guarantee a perfect response. It is a guide for identifying weaknesses before a prompt is submitted.

The objective is to make prompts clear, relevant, complete, and appropriate for their intended purpose.

### 6.5 Additional Components That Strengthen a Prompt

Some tasks benefit from additional components beyond the core prompt structure.

**Examples**
- Demonstrate the expected result or behavior.
- Clarify requirements that may be difficult to describe.
- Provide a reference for the desired structure or output.

**Scope**
- Define the boundaries of the task.
- Identify which parts of an existing system may be modified.
- Specify what must remain unchanged.

**Validation**
- Define how the result should be evaluated.
- Include relevant checks or tests.
- Compare the final result against the original requirements.

These components are particularly useful for complex tasks, software development, and AI-assisted workflows.

**Important Principle:**

Examples clarify expectations, scope controls changes, and validation checks results.

**Assumptions and Missing Information**

- Identify information that is necessary but missing.
- Ask clarifying questions when missing information materially affects the result.
- When reasonable, state assumptions explicitly before proceeding.
- Never present an assumption as confirmed information.

**Important Principle:**

A prompt should provide enough information for the task, but an AI assistant should also recognize when clarification is necessary.

**Validation Standards**

- Distinguish between recommended tests and tests actually performed.
- Report test results accurately.
- Identify unresolved issues and limitations.
- Do not claim successful execution or verification without evidence.