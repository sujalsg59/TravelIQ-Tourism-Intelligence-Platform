import numpy as np
import pandas as pd


def generate_recommendations(
    artifact,
    user_id=None,
    preferred_attraction_id=None,
    method="collaborative",
    top_n=5
):

    item_ids = np.asarray(
        artifact["item_ids"]
    )

    item_to_index = artifact["item_to_index"]

    popularity = np.asarray(
        artifact["popularity_scores"],
        dtype=float
    ).copy()

    collaborative = np.asarray(
        artifact["collaborative_similarity"]
    )

    content = np.asarray(
        artifact["content_similarity"]
    )

    visited_indices = []

    user_to_index = artifact["user_to_index"]

    if user_id in user_to_index:

        user_index = user_to_index[user_id]

        user_row = artifact["user_item_matrix"][
            user_index
        ]

        visited_indices = user_row.nonzero()[1].tolist()

    seed_indices = visited_indices.copy()

    if preferred_attraction_id in item_to_index:

        preferred_index = item_to_index[
            preferred_attraction_id
        ]

        seed_indices.append(preferred_index)

    seed_indices = list(set(seed_indices))

    if not seed_indices:

        scores = popularity.copy()

        actual_method = "popularity"

    elif method == "collaborative":

        scores = collaborative[
            seed_indices
        ].mean(axis=0)

        actual_method = "collaborative"

    elif method == "content":

        scores = content[
            seed_indices
        ].mean(axis=0)

        actual_method = "content"

    elif method == "hybrid":

        collaborative_scores = collaborative[
            seed_indices
        ].mean(axis=0)

        content_scores = content[
            seed_indices
        ].mean(axis=0)

        scores = (
            0.6 * collaborative_scores
            + 0.2 * content_scores
            + 0.2 * popularity
        )

        actual_method = "hybrid"

    else:

        scores = popularity.copy()

        actual_method = "popularity"

    scores = np.asarray(
        scores,
        dtype=float
    ).copy()

    # Exclude previously visited attractions

    scores[visited_indices] = -np.inf

    # Exclude selected seed attraction

    if preferred_attraction_id in item_to_index:

        scores[
            item_to_index[preferred_attraction_id]
        ] = -np.inf

    ranked_indices = np.argsort(
        -scores,
        kind="stable"
    )

    ranked_indices = [
        i for i in ranked_indices
        if np.isfinite(scores[i])
    ][:top_n]

    results = pd.DataFrame({
        "AttractionId": item_ids[ranked_indices],
        "RecommendationScore": scores[ranked_indices]
    })

    results.insert(
        0,
        "Rank",
        range(1, len(results) + 1)
    )

    return results, actual_method