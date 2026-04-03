import pandas as pd

def rank_candidates(df, scores):
    df['score'] = scores
    ranked = df.sort_values(by='score', ascending=False)
    return ranked