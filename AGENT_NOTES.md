  # AI Basics

1.LLM
A Large Language Model is an AI model that understands
and generates human language.

2. Prompt
A prompt is a question or instruction given to an AI model.

3. Tokens
Tokens are small units of text that an AI model processes.

4. Tool Use
Tool use allows an AI agent to call external functions
to retrieve information or perform tasks.

5. Agent Loop
An agent understands a request, selects a tool, executes
the tool, checks the result and continues until the task
is completed.

# free ai otions
Feature 	Ollama	   Google Gemini API	 Groq
Type	    Local	   Online	             Online
Free option	Yes	       Selected models	     Free tier
Python support	Yes  	Yes	                  Yes
Tool calling Supported models	Supported models	Yes
API key	Not needed locally	Required	     Required
Speed	Depends on laptop	Internet dependent	Fast cloud inference

## 3. Official Research Links

- Ollama: https://ollama.com/
- Ollama tool calling: https://docs.ollama.com/capabilities/tool-calling
- Google Gemini: https://ai.google.dev/
- Gemini rate limits: https://ai.google.dev/gemini-api/docs/rate-limits
- Groq: https://console.groq.com/docs/overview
- Groq rate limits: https://console.groq.com/docs/rate-limits

## 4. Employee Agent Tools

The following read-only tools were created:

- list_employees: Lists employees and filters by department.
- get_employee: Finds an employee using their ID.
- count_employees: Returns the total employee count.
- salary_summary: Returns employee count, total salary
  and average salary.

# QUESTIONS:

1. What is the difference between a chatbot and an AI agent?
2. Why does an AI agent need tool descriptions?
3. Why should an agent ask for confirmation before updating or deleting data?
4. Which free AI option would you choose and why?
5. What are two ways an AI agent could help your company's Employee Management System?

ANSWERS:

1ans : A chatbot answers our questions and AI agent can understand our requests, use tools and
       perform tasks for us.

2ans : Tool descriptions help the AI agent understand each tool.
       They help the agent choose the correct tool for a task.

3ans : An AI agent should ask for confirmation to avoid mistakes and prevent unwanted changes or
       or loss of imortant data

4ans : I would choose Google Gemini because it has a free option, is easy to use and helps with
       learning, coding and answering the questions

5ans : - it can search for employees and show their details.
         it can add or update employee details after getting permission from the user.