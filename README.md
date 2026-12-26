# Company documents assistant

A small RAG project. You ask a question, the program finds the right text in the company documents and answers from it. It also shows which text it used.

The documents in `docs` are made up.

## How it works

1. Every paragraph in `docs` is one chunk, with the title of the document in front.
2. The chunks are turned into vectors with `all-MiniLM-L6-v2`.
3. For a question, the 3 closest chunks are found with cosine similarity.
4. A small language model (`Qwen2.5-1.5B-Instruct`) gets these chunks and the question. If the answer is not in the text, it should say so.

Everything runs on your own computer. No API key is needed.

## Run it

You need Python 3.10 or newer. In this folder:

```
pip install -r requirements.txt
streamlit run app.py
```

The first question needs internet, because the language model (about 3 GB) is downloaded. Without a graphics card one answer can take from a few seconds to a minute.

`python rag.py` works too, without the web page.

## Test

`questions.csv` has 12 questions. For 10 of them the answer is in the documents, for 2 it is not.

Search, for the 10 questions with an answer:

| Chunks | Right document found |
|---|---|
| 1 | 10 of 10 |
| 3 | 10 of 10 |

Answers, checked by hand for all 12 questions:

| Model | Right and complete |
|---|---|
| Qwen2.5-0.5B-Instruct | 9 of 12 |
| Qwen2.5-1.5B-Instruct | 11 of 12 |

- The smaller model made up a salary for "How much does a senior developer earn?", although the documents say nothing about it. The bigger one says that it could not find the answer.
- For "Can I work from Spain for a week?" the bigger model says yes, up to ten days per year, but forgets that HR has to approve it.

This is a very small test with 5 short documents, so it does not say much about bigger collections.

`python evaluate.py` tests the search. `python evaluate.py answers` also prints all answers next to the expected ones.

## Next steps

- add more questions, also harder ones
- try longer documents and PDF files
