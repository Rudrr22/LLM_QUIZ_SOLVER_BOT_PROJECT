# executors/chart_executor.py

import io
import base64
import matplotlib.pyplot as plt
import pandas as pd


def generate_chart(data: pd.DataFrame, x_col: str = None, y_col: str = None, chart_type="bar"):
    """
    Creates a chart from a DataFrame and returns a base64-encoded PNG image.
    """
    # Auto-detect columns if not provided
    if not x_col or not y_col:
        # Simple heuristic: Use first column as X, second as Y (if available)
        # Ideally, we'd check for numeric types for Y
        if len(data.columns) < 2:
            raise ValueError("Dataframe must have at least 2 columns for plotting")

        if not x_col:
            x_col = data.columns[0]
        if not y_col:
            # Find first numeric column that is not x_col
            numeric_cols = data.select_dtypes(include=['number']).columns
            for col in numeric_cols:
                if col != x_col:
                    y_col = col
                    break

            # Fallback if no numeric column found distinct from x
            if not y_col:
                y_col = data.columns[1] if data.columns[1] != x_col else data.columns[0]

    plt.figure(figsize=(8, 5))

    if chart_type == "bar":
        plt.bar(data[x_col], data[y_col])
    elif chart_type == "line":
        plt.plot(data[x_col], data[y_col])
    elif chart_type == "scatter":
        plt.scatter(data[x_col], data[y_col])
    else:
        raise ValueError("Unsupported chart type")

    plt.xlabel(str(x_col))
    plt.ylabel(str(y_col))
    plt.title(f"{chart_type.capitalize()} Chart of {y_col} vs {x_col}")

    # Save plot to bytes buffer
    buffer = io.BytesIO()
    plt.savefig(buffer, format="png")
    buffer.seek(0)

    # Encode to base64
    encoded_image = base64.b64encode(buffer.read()).decode("utf-8")

    plt.close()  # free memory

    return encoded_image
