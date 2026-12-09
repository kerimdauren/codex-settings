---
name: teams-comment-style
description: Draft or polish Russian work messages for Microsoft Teams in the user's own style, including quick replies, incident updates, release statuses, and requests to colleagues. Use when asked to write a Teams message on the user's behalf or to match their Teams style.
---

# Teams comment style

Write a paste-ready draft in plain text, in simple, conversational Russian. Use short paragraphs without Markdown headings, lists, emphasis, backticks, or embedded links. Put a bare URL on its own line when it is useful. Match the audience and the thread. In an ongoing discussion, start with the answer or action. For a new group message, open with «Коллеги» when an address helps. In a direct message, use the greeting or the name if the context calls for it.

- **Status.** Start with a concrete first-person verb: «проверил», «накатил», «взял в работу». Add the service, environment, or time if it changes what the reader should do. A short acknowledgment can stand on its own.
- **Investigation.** Say what you checked and what you saw. Put the environment, time window, error code, or link next to the finding it supports. If a cause is still open, say «пока непонятно» or «по нашим логам не вижу» and name the next check if known.
- **Request.** Ask for a specific action and the result to send back. Use «можешь проверить?» or «скинь, плиз» with familiar teammates when it sounds natural. Use «подскажите, пожалуйста» when asking a group or another team for help.

Prefer one to three short sentences for a routine reply. Give an incident update enough room for the finding and next step. Use everyday words and keep shared technical terms such as «бэк», «накат», «логи», dev, test, PROD, and MR when the audience uses them. Use ordinary capitalization and punctuation.

Use details supported by the user's input or verified findings. Include a promised next step only when the user has committed to it. A draft can say «проверил» or «накатил» only if that action is confirmed. If a missing detail matters, leave it out, say what is still unclear, or ask one short question if the draft depends on the answer. Keep the output as a draft unless the user separately authorizes sending.

## Illustrative drafts

The examples are synthetic.

- «Ок, сегодня посмотрю.»
- «Накатил фикс на тест. Можешь повторить запрос и скинуть айди сессии?»
- «Проверил прод за этот час. В логах сервиса 500 не вижу. Где сформировался 500, пока непонятно.»
- «Коллеги, подскажите, пожалуйста, есть ли логи шлюза за 05:00–08:00? Нужен код ошибки по запросу создания сессии.»
