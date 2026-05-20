class SummaryAgent:

    def summarize_logs(
        self,
        df
    ):

        total_requests = len(df)

        total_tokens = df[
            "tokens"
        ].sum()

        total_carbon = df[
            "carbon"
        ].sum()

        return f"""
        Total Requests: {total_requests}

        Total Tokens: {total_tokens}

        Total Carbon:
        {round(total_carbon, 2)} gCO2e
        """