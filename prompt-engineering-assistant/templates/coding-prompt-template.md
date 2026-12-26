# Coding Prompt Template

Use this template when asking an AI to help with programming tasks, including generating code, debugging errors, explaining code, or reviewing an implementation.

## 1. Task Type

Identify what kind of programming assistance you need.

Examples:
- Code Generation
- Debugging
- Code Explanation
- Code Review
- Refactoring
- Feature Development

## 2. Project Context

Describe the project and the relevant technologies.

Include:
- Project purpose
- Programming language
- Framework or libraries
- Relevant files or components
- Existing implementation, if applicable

## 3. Objective

Clearly explain what you want the AI to accomplish.

Example:
Implement a task creation feature that allows students to add tasks with titles and due dates.

## 4. Instructions

Break the programming task into specific requirements.

Example:
1. Create a function for adding a task.
2. Validate the task title.
3. Store the task information.
4. Update the displayed task list.
5. Explain how the implementation works.

## 5. Constraints

Specify technical requirements and limitations.

Examples:
- Use JavaScript and React.
- Follow the existing project structure.
- Do not introduce additional libraries.
- Preserve existing functionality.
- Avoid rewriting unrelated components.

## 6. Expected Output

Describe what you want the AI to provide.

Examples:
- Complete code implementation
- Explanation of modified code
- List of changed files
- Debugging steps
- Testing suggestions

## 7. Error Information (For Debugging)

When debugging, provide:
- The relevant code.
- The complete error message.
- The expected behavior.
- The actual behavior.
- Steps to reproduce the issue.

Do not provide only a vague description such as "My code is broken."

## Copy-and-Use Template

Task Type:
[Code generation / Debugging / Explanation / Review / Refactoring / Feature development]

Project Context:
- Project:
- Language:
- Framework or libraries:
- Relevant files:
- Existing implementation:

Objective:
[Describe the programming task or problem.]

Requirements:
1. [Requirement 1]
2. [Requirement 2]
3. [Requirement 3]

Constraints:
- [Technical requirement]
- [Limitation]
- [Existing functionality that must be preserved]

Expected Output:
[Describe the code, explanation, or other result you need.]

Additional Information:
[Relevant code, error messages, screenshots described in text, or other details.]

## Example: StudySync Task Creation Feature

Task Type:
Feature Development

Project Context:
- Project: StudySync student productivity dashboard
- Language: JavaScript
- Framework: React
- Build tool: Vite
- Relevant component: Task management component

Objective:
Implement a feature that allows students to create and display tasks.

Requirements:
1. Allow users to enter a task title.
2. Allow users to set a due date.
3. Display newly created tasks.
4. Allow users to mark tasks as completed.
5. Prevent tasks with empty titles from being submitted.

Constraints:
- Use the existing React project structure.
- Use the current styling approach.
- Do not introduce additional libraries.
- Preserve existing functionality.

Expected Output:
1. Explain the proposed implementation.
2. Identify the files that need modification.
3. Provide the code for each affected file or clearly identified code changes.
4. Explain how the implementation works.
5. Suggest ways to test the feature.

## Usage Notes

- Provide relevant code instead of describing the entire project vaguely.
- Include complete error messages when debugging.
- Identify technical constraints before requesting implementation.
- Ask for explanations when you want to understand the solution.
- Request small, reviewable changes for complex features.
- Test generated code before integrating it into your project.
- Never assume generated code is correct simply because it runs.

## Final Reminder

A useful coding prompt does more than request code. It explains the project, defines the problem, identifies constraints, and specifies how the result should be delivered.