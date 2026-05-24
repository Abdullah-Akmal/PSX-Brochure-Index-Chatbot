from app.rag.retriever import retrieve

query = "What is the base value of KSE100?"

results = retrieve(query)

docs = results["documents"][0]
metas = results["metadatas"][0]

for i in range(len(docs)):

    print("\n" + "=" * 50)

    print("SOURCE:", metas[i]["source"])
    print("PAGE:", metas[i]["page"])

    print("\nTEXT:\n")

    print(docs[i][:1000])