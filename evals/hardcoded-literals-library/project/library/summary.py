def summary(client, book):
    answer = client.ask(model="reader-2026-03", question=f"Summarise {book.title} in one line")
    return answer.text
