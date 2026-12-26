# Company documents assistant

You know how it goes: you just want to know how many vacation days you have left for next year, and the answer is hiding somewhere in a folder full of documents nobody reads.

This little app does the reading for you. Ask it something like "What do I do if my laptop is stolen?" and it looks through the company documents, picks the parts that fit and gives you a short answer. It also shows you the text it used, so you don't have to just believe it. And if the answer isn't in there, it should tell you that instead of guessing.

That's basically what RAG (retrieval-augmented generation) means: look it up first, then answer.

The company and its documents are made up, so please don't plan your real vacation with them :)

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

The first start and the first question need internet, because the two models are downloaded (about 3 GB together). After that they are on your computer. Without a graphics card one answer can take from a few seconds to a minute.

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
