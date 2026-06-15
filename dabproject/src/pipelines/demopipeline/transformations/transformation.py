from pyspark import pipelines as dp

@dp.table
def range_table():
    return spark.range(10)