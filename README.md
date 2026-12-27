<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/chat-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/chat-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/chat-dark.svg">
  <img src="assets/chat-light.svg" width="100%" alt="Chat with Fernando Paiva: I build whole SaaS products, from database to app store. Three are live: Trivu, Agefy and Waply.">
</picture>

### The three that are live

<p align="center">
<a href="https://www.trivu.com.br"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/trivu-dark.svg"><img src="assets/trivu-light.svg" width="270" alt="Trivu: scheduling and management for salons and barbershops"></picture></a>
<a href="https://agefy.chat"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/agefy-dark.svg"><img src="assets/agefy-light.svg" width="270" alt="Agefy: customers book without leaving WhatsApp"></picture></a>
<a href="https://waply.dev"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/waply-dark.svg"><img src="assets/waply-light.svg" width="270" alt="Waply: WhatsApp API for software and AI agents"></picture></a>
</p>

### What happens when Waply sends a message

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/path-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/path-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/path-dark.svg">
  <img src="assets/path-light.svg" width="100%" alt="Your system or AI agent calls the .NET 10 API, which saves the message and returns 202. PostgreSQL holds the queue, the Worker sends, WhatsApp delivers and a webhook brings back the status.">
</picture>

The message and its send task are saved in the same transaction. If Meta's response gets lost along the way, the system doesn't resend on its own: it waits for the webhook to say what happened, so nobody gets the same message twice.

### Keep the conversation going

<details>
<summary><b>What's your stack?</b></summary>
<br>

| | |
|---|---|
| **Back end** | C#, ASP.NET Core, Entity Framework Core, SignalR |
| **Front end** | React, Next.js, TypeScript, Tailwind CSS |
| **Mobile** | Flutter, with a published app |
| **Data** | PostgreSQL, SQL Server, MySQL, Firebird, ETL with Python and R |
| **Integrations** | WhatsApp Cloud API, PIX, webhooks, MCP, Claude |
| **Operations** | Docker, GitHub Actions, Linux, Nginx |

</details>

<details>
<summary><b>Any code I can read?</b></summary>
<br>

The three products are closed source, but [**whatsapp-crm**](https://github.com/fernandpaiva/whatsapp-crm) is open: a WhatsApp simulator connected to a CRM in real time, built with .NET 8, PostgreSQL, SignalR and Next.js. Its README (in Portuguese) explains the reason behind each choice, and everything starts with `docker compose up --build`.

</details>

<details>
<summary><b>What did you do before your own products?</b></summary>
<br>

Data migration at Data System, from 2022 to 2026, starting as an intern. I moved customers from legacy systems to the company's products: extracting, cleaning, validating and loading SQL Server, PostgreSQL, MySQL and Firebird databases.

</details>

<details>
<summary><b>How do I reach you?</b></summary>
<br>

On [**LinkedIn**](https://www.linkedin.com/in/fernando-paiva-12b8371b1). I'm available for remote work.

</details>
