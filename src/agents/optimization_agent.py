class OptimizationAgent:

    def recommend(
        self,
        model,
        carbon,
        prompt
    ):

        recommendations = []

        if carbon > 10:

            recommendations.append(
                "Use smaller models for lower emissions."
            )

        if "image" in prompt.lower():

            recommendations.append(
                "Vision models consume higher GPU power."
            )

        if "summary" in prompt.lower():

            recommendations.append(
                "Use GPT-4o Mini for summarization tasks."
            )

        recommendations.append(
            "Schedule workloads during low carbon intensity periods."
        )

        return recommendations