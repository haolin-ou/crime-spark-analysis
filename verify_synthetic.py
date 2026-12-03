"""Run preserved notebook queries on six explicitly synthetic rows, not real data."""
import json
from pathlib import Path
import pandas as pd
from pyspark.sql import SparkSession, functions as F
root=Path(__file__).resolve().parent
spark=SparkSession.builder.master('local[1]').appName('crime-synthetic-check').config('spark.ui.enabled','false').getOrCreate()
try:
 raw=spark.sql("""SELECT * FROM VALUES
 ('2024-01','Alpha Police','A1','Theft',NULL),
 ('2024-01','Alpha Police','A1','Theft',NULL),
 ('2024-02','Alpha Police','A2','Burglary',NULL),
 ('2024-02','Alpha Police',NULL,'Theft',NULL),
 ('2024-01','Beta Police','B1','Theft',NULL),
 ('2024-02','Beta Police',' ','Burglary',NULL)
 AS rows(Month, `Reported by`, `LSOA name`, `Crime type`, Context)""")
 def small_table(df):return pd.DataFrame([r.asDict() for r in df.collect()],columns=df.columns)
 ns={'spark':spark,'F':F,'pd':pd,'crime_raw':raw,'crime_n':6,'small_table':small_table,'display':lambda x:None}
 nb=json.loads((root/'analysis.ipynb').read_text(encoding='utf8'))
 for i in [4,6,8,10]:exec(compile(''.join(nb['cells'][i]['source']),f'notebook-cell-{i}','exec'),ns)
 assert dict(zip(ns['area_totals'].Area,ns['area_totals'].Crime_Count))=={'Alpha':4,'Beta':2}
 assert ns['missing_lsoa']==2
 assert ns['monthly'].Crime_Count.sum()==6
 top=ns['top_lsoa'];assert len(top)==3
 a=top[(top.Area=='Alpha') & (top.LSOA_Rank==1)].iloc[0]
 assert (a.LSOA_Name,int(a.Crime_Count),a.Most_Common_Crime_Type)==('A1',2,'Theft')
 extremes=ns['monthly_extremes'].set_index('Area')
 assert extremes.loc['Alpha','Highest_Month']=='2024-01'
 assert extremes.loc['Alpha','Lowest_Month']=='2024-01'
 report={'scope':'Six synthetic rows; original notebook cleaning and SQL cells only, not original dataset or charts','spark_version':spark.version,'passed':True,'checks':['area totals','blank and null LSOA filtering','monthly total conservation','top LSOA and dominant type','deterministic month tie-breaking'],'rows':6}
 (root/'synthetic-verification.json').write_text(json.dumps(report,indent=2),encoding='utf8');print('FIXTURE_RESULT',json.dumps(report))
finally:spark.stop()
