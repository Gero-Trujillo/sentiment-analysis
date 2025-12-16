def calculate_statistics(comments):
    positive_count = sum(1 for comment in comments if comment['sentiment'] == 'Positive')
    negative_count = sum(1 for comment in comments if comment['sentiment'] == 'Negative')
    
    total_comments = len(comments)
    
    statistics = {
        'total_comments': total_comments,
        'positive_count': positive_count,
        'negative_count': negative_count,
        'positive_percentage': (positive_count / total_comments * 100) if total_comments > 0 else 0,
        'negative_percentage': (negative_count / total_comments * 100) if total_comments > 0 else 0,
    }
    
    return statistics

def display_statistics(statistics):
    print("Total de Comentarios:", statistics['total_comments'])
    print("Comentarios Positivos:", statistics['positive_count'], f"({statistics['positive_percentage']:.2f}%)")
    print("Comentarios Negativos:", statistics['negative_count'], f"({statistics['negative_percentage']:.2f}%)")