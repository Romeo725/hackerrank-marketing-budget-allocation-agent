def retrieval_score(
    expected_docs,
    retrieved_docs
):

    overlap = len(
        set(expected_docs)
        &
        set(retrieved_docs)
    )

    return overlap / len(expected_docs)