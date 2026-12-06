import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    data = np.array(data)

    res = {}
    res["mean"] = np.mean(data)
    res["median"] = np.median(data)

    values, counts = np.unique(data, return_counts=True)
    res["mode"] = values[np.argmax(counts)]

    # 方差与标准差
    res["variance"] = np.var(data)
    res["standard_deviation"] = np.std(data)

    # 百分位数
    q1, q2, q3 = np.percentile(data, [25, 50, 75])

    # res["percentiles"] = {
    #     "25th_percentile": q1,
    #     "50th_percentile": q2,
    #     "75th_percentile": q3
    # }

    res["25th_percentile"] = q1
    res["50th_percentile"] = q2
    res["75th_percentile"] = q3

    # 四分位距
    res["interquartile_range"] = q3 - q1

    return res
