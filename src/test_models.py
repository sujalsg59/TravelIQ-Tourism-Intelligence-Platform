import json

from utils.model_loader import (
    load_regression_model,
    load_regression_metadata,
    load_classification_model,
    load_classification_metadata,
    load_classification_encoder,
    load_recommendation_model,
    load_recommendation_metadata
)


# ==========================================
# MODEL INSPECTION FUNCTION
# ==========================================

def inspect_model(name, model):

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    print("Object type:", type(model))

    if hasattr(model, "feature_names_in_"):

        print(
            "Input features:",
            list(model.feature_names_in_)
        )

    if hasattr(model, "n_features_in_"):

        print(
            "Number of features:",
            model.n_features_in_
        )

    if hasattr(model, "named_steps"):

        print(
            "Pipeline steps:",
            list(model.named_steps.keys())
        )

    if isinstance(model, dict):

        print("Dictionary keys:")

        for key, value in model.items():

            print(
                f"  {key}: {type(value).__name__}",
                getattr(value, "shape", "")
            )


# ==========================================
# REGRESSION MODEL
# ==========================================

regression_model = load_regression_model()

regression_metadata = load_regression_metadata()

inspect_model(
    "REGRESSION MODEL",
    regression_model
)

print("\nRegression metadata:")

print(
    json.dumps(
        regression_metadata,
        indent=4
    )
)


# ==========================================
# CLASSIFICATION MODEL
# ==========================================

classification_model = load_classification_model()

classification_metadata = load_classification_metadata()

label_encoder = load_classification_encoder()

inspect_model(
    "CLASSIFICATION MODEL",
    classification_model
)

print("\nClassification metadata:")

print(
    json.dumps(
        classification_metadata,
        indent=4
    )
)

print("\nLabel encoder classes:")

print(
    getattr(
        label_encoder,
        "classes_",
        "Classes not available"
    )
)


# ==========================================
# RECOMMENDATION MODEL
# ==========================================

recommendation_model = load_recommendation_model()

recommendation_metadata = load_recommendation_metadata()

inspect_model(
    "RECOMMENDATION MODEL",
    recommendation_model
)

print("\nRecommendation metadata:")

print(
    json.dumps(
        recommendation_metadata,
        indent=4
    )
)


# ==========================================
# FINAL STATUS
# ==========================================

print("\n" + "=" * 60)

print("ALL MODEL ARTIFACTS LOADED SUCCESSFULLY")

print("=" * 60)