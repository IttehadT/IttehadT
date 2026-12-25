<!-- Profile README for IttehadT. All artwork is stored with this profile. -->
<picture><source media="(prefers-reduced-motion: reduce) and (max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/developer-still-mobile-dark.svg"><source media="(prefers-reduced-motion: reduce) and (max-width: 640px)" srcset="./assets/developer-still-mobile-light.svg"><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/developer-still-dark.svg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/developer-still-light.svg"><source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/developer-mobile-dark.svg"><source media="(max-width: 640px)" srcset="./assets/developer-mobile-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/developer-dark.svg"><img width="100%" alt="Ittehad Ahmed Tausif · Software engineer · Networking, cybersecurity and DevOps · A developer in a hoodie and headphones working on a laptop" src="./assets/developer-light.svg"></picture>

<p align="center">
  <a aria-disabled="true" title="Portfolio is disabled"><picture><source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/portfolio-mobile-dark.svg"><source media="(max-width: 640px)" srcset="./assets/portfolio-mobile-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/portfolio-dark.svg"><img alt="Portfolio (disabled)" src="./assets/portfolio-light.svg"></picture></a>
  <a href="https://github.com/IttehadT"><picture><source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/github-mobile-dark.svg"><source media="(max-width: 640px)" srcset="./assets/github-mobile-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/github-dark.svg"><img alt="GitHub" src="./assets/github-light.svg"></picture></a>
  <a href="https://www.linkedin.com/in/ittehadahmedtausif"><picture><source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/linkedin-mobile-dark.svg"><source media="(max-width: 640px)" srcset="./assets/linkedin-mobile-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/linkedin-dark.svg"><img alt="LinkedIn" src="./assets/linkedin-light.svg"></picture></a>
  <a href="mailto:ittehad.ahmed.tausif@g.bracu.ac.bd"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/email-dark.svg"><img alt="Email Ittehad Ahmed Tausif" src="./assets/email-light.svg"></picture></a>&nbsp;<a aria-disabled="true" title="Download CV is disabled"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cv-dark.svg"><img alt="Download CV (disabled)" src="./assets/cv-light.svg"></picture></a>
</p>

**I’m a hacker turned software engineer.** I build backend systems for scale. I trace requests from DNS to the database to find bottlenecks and limit what each service can access.

---

<img src="./assets/projects.svg" width="23" height="23" align="absmiddle" alt=""> **Projects**

<a href="https://www.crabu.org/"><picture><source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/crabu-mobile-dark.svg"><source media="(max-width: 640px)" srcset="./assets/crabu-mobile-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/crabu-dark.svg"><img width="100%" alt="CRABU · All-in-one platform for BRAC University students · ~400 users" src="./assets/crabu-light.svg"></picture></a>

**CRABU** brings academics, campus services and shopping together for BRAC University students.  
[Visit website](https://www.crabu.org/) · [GitHub](https://github.com/IttehadT/CRAB-University) · [Architecture](./architecture/crabu.svg)

- My **API design** gives web, mobile and AI clients the same scheduling and access rules.
- **Catalog sync** updates eight SQL tables from one snapshot in a single transaction.
- **Automated checks** find vacant labs and close expired section swaps at semester rollover.
- **Ownership checks** protect saved schedules. Staff tools require a separate role check.

<img src="./assets/circuit.svg" width="20" height="20" align="absmiddle" alt=""> **Circuit Simulator**  
A virtual electronics lab for wiring circuits and measuring their output.  
[Visit website](https://www.crabu.org/dashboard/circuits) · [GitHub](https://github.com/IttehadT/virtual-engineering-lab) · [Architecture](./architecture/circuit.svg)

- **One circuit model** keeps the breadboard, pin diagram and schematic in sync.
- **Automated tests** compare voltages for all eight input combinations across these views.
- The **local API** rejects cross-origin requests and oversized submissions.

<img src="./assets/mcp.svg" width="20" height="20" align="absmiddle" alt=""> **MCP integrations** · [CRABU](https://www.crabu.org/) · [madethis.cv](https://madethis.cv/)  
I designed two Model Context Protocol workflows for AI assistants.  
[GitHub](https://github.com/IttehadT/madethis) · [MCP](https://github.com/IttehadT/madethis/blob/main/docs/PROJECT.md#10-mcp-server) · [API](https://github.com/IttehadT/madethis/blob/main/docs/PROJECT.md#9-api-contract) · [Architecture](./architecture/mcp.svg)

- **CRABU** ranks schedules by student preferences and prevents duplicate saves on retries.
- **madethis.cv** limits tool permissions and requires owner approval for DNS changes.

<img src="./assets/shop.svg" width="20" height="20" align="absmiddle" alt=""> **Crab Shop**  
A campus storefront for products and custom services.  
[Visit website](https://www.crabu.org/shop) · [GitHub](https://github.com/IttehadT/CRAB-University/tree/main/web/src/app/shop) · [Architecture](./architecture/shop.svg)

- **Checkout** locks stock rows so two buyers can’t reserve the last unit at once.
- I built **background jobs** to release expired reservations and retry failed emails.
- **File permissions** restrict each upload to its buyer and authorized staff.

<img src="./assets/profile.svg" width="20" height="20" align="absmiddle" alt=""> **madethis.cv**  
One handle for a personal subdomain, portfolio and inbox.  
[Visit website](https://madethis.cv/) · [GitHub](https://github.com/IttehadT/madethis) · [Architecture](./architecture/madethis.svg)

- The **routing design** uses one wildcard DNS record for all hosted portfolios.
- **Password resets** automatically revoke sessions across devices.
- **Version checks** stop a sign-in if the password changed while the server was validating it.

---

<img src="./assets/pull.svg" width="23" height="23" align="absmiddle" alt=""> **Open source**

- [**AWS CDK #40225**](https://github.com/aws/aws-cdk/pull/40225) · `Open` Handle trailing dots in Route 53 zone names during cross-account delegation.
- [**Ansible #13623**](https://github.com/ansible-collections/community.general/pull/13623) · `Open` Let `nsupdate` merge DNS values without replacing existing records.

---

**Engineering toolkit**

<picture><source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/toolkit-mobile-dark.svg"><source media="(max-width: 640px)" srcset="./assets/toolkit-mobile-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/toolkit-dark.svg"><img width="100%" alt="Networking &amp; DevOps · DNS, NGINX, Linux, Docker, Oracle Cloud, GitHub Actions. Application security · OAuth, Access control, Session management, Spring Security. Languages · TypeScript, Python, Java, C++, JavaScript, SQL. Frameworks · Spring Boot, FastAPI, Express, Next.js, React. Data systems · PostgreSQL, MySQL, TiDB, Redis, MongoDB." src="./assets/toolkit-light.svg"></picture>

---

<img src="./assets/book.svg" width="23" height="23" align="absmiddle" alt=""> **Research & teaching**

I study Computer Science and Engineering at **BRAC University**. My main research interests are networking and cybersecurity. I also work with NLP, large language models (LLMs) and retrieval-augmented generation.

I teach robotics at **Octobrain** and mentor students on BRAC University’s **First Year Advising Team**. I previously taught Python as a section leader for **Stanford’s Code in Place**.

<!--
## Achievements

- Full scholarship at BRAC University
- Finalist at the Impact Dhaka AI Hackathon
-->

<!-- profile-stats:start -->
<a href="https://github.com/IttehadT?tab=overview"><picture><source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/activity-mobile-dark.svg"><source media="(max-width: 640px)" srcset="./assets/activity-mobile-light.svg"><source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg"><img width="100%" alt="GitHub stats · 1,459 contributions · 27-day longest streak · 20 public repositories · 7 public pull requests" src="./assets/activity-light.svg"></picture></a>

**Languages across projects** · 12

<code>C</code> <code>CSS</code> <code>Dockerfile</code> <code>HTML</code> <code>Java</code> <code>JavaScript</code> <code>MDX</code> <code>PowerShell</code> <code>Python</code> <code>SCSS</code> <code>SQL</code> <code>TypeScript</code>
<!-- profile-stats:end -->
