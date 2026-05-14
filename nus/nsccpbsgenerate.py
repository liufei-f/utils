from glob import glob
import pandas as pd
import os
from pathlib import Path




template = '''
import os
import pandas as pd
cell_type = 'VARIABLE'

gtex_ref_path = "/home/users/nus/e1124850/e1124850/locuscompare2pluefile/reference/GTEx_Analysis_2021-02-11_v10_WholeGenomeSeq_953Indiv.lookup_table.txt.gz"
reference = pd.read_csv(gtex_ref_path, sep='\t')
reference = reference[reference['rs_id_dbSNP155_GRCh38p13'] != '.']
reference['variant_id'] = reference['variant_id'].apply(lambda x: '_'.join(x.split('_')[:4]))
reference.index = reference['variant_id']

# reference = pd.read_csv('/data/projects/11003054/e1124850/locuscompare2pluefile/reference/GTEx_Analysis_2021-02-11_v10_WholeGenomeSeq_953Indiv.lookup_table.txt.gz',sep='\t')
# reference['variant_id'] = reference['chr'] + '_' + reference['pos'].astype(str) + '_' + reference['ref'] + '_' + reference['alt']

total_df = pd.DataFrame()
for chrom in range(1, 23):
    df = pd.read_parquet(f'/data/projects/11003054/e1124850/locuscompare3/caqtl/tenk10k_caQTL/{cell_type}/TenK10K.cis_qtl_pairs.chr{chrom}.parquet')
    df['phenotype_id'] = df['phenotype_id'].apply(lambda x: x.replace(":", '_').replace('-', '_'))
    df['variant_id'] = df['variant_id'].apply(lambda x: "chr"+x.replace(":", '_'))
    df['ref'] = df['variant_id'].apply(lambda x: x.split('_')[2])
    df['alt'] = df['variant_id'].apply(lambda x: x.split('_')[3]) # 106024339
    # common_snp = list(set(df['variant_id']) & set(reference['variant_id'])) 
    # df = df[df['variant_id'].isin(common_snp)] # 78022898
    # Only keep SNPs
    df = df[df['ref'].str.len() == 1]
    df = df[df['alt'].str.len() == 1]
    df['maf'] = df['af'].apply(lambda x: min(x, 1-x))
    df = df[['variant_id', 'phenotype_id', 'pval_nominal', 'slope', 'slope_se', 'maf', 'ref', 'alt']]

    df = df.merge(
        reference[['rs_id_dbSNP155_GRCh38p13']],
        how='left',
        left_on='variant_id',  # 使用 'variant_id' 列
        right_index=True       # 使用 reference 的索引
    )
    total_df = pd.concat([total_df, df])
total_df.to_csv(f'/data/projects/11003054/e1124850/locuscompare3/caqtl/tenk10k_caQTL/{cell_type}/TenK10K.cis_qtl_pairs.allchr.tsv.gz', sep = '\t', compression = 'gzip', index=False)

    '''

pbstemplat='''#PBS -q normal
#PBS -l select=1:ncpus=2:mem=MEMORYG
#PBS -l walltime=TIME:00:00
#PBS -P 11003054
#PBS -N OUTNAME
#PBS -o /home/users/nus/e1124850/scratch/qsub_dir/OUTNAME.o
#PBS -e /home/users/nus/e1124850/scratch/qsub_dir/OUTNAME.e



source /home/project/11003054/e1124850/MM/software/anaconda3/etc/profile.d/conda.sh
conda deactivate
conda deactivate
conda activate CONDAENVIRONMENT


python /home/users/nus/e1124850/scratch/qsub_dir/JOBNAME/OUTNAME.py
'''


    
    
variables = [
    'ASDC',
    'B_intermediate',
    'B_memory',
    'B_naive',
    'CD4_CTL',
    'CD4_Naive',
    'CD14_Mono',
    'CD16_Mono',
    'CD4_Proliferating',
    'CD4_TCM',
    'CD4_TEM',
    'CD8_Naive'
    'CD8_TCM',
    'CD8_TEM',
    'HSPC',
    'MAIT',
    'NK',
    'NK_CD56bright',
    'NK_Proliferating',
    'Plasmablast',
    'Treg',
    'cDC1',
    'cDC2',
    'dnT',
    'gdT',
    'pDC',]
    
MEMORY = 800
TIME = 24
CONDAENVIRONMENT = 'bio'

job_name = 'tenk10k_caQTL' # need to change this for different jobs, e.g. eqtl, caqtl, etc. This will be used in the output file name and job name in PBS.

python_file_dir = f'/Users/phoebel/{job_name}'
pbs_dir = f'/Users/phoebel/{job_name}_pbs'
Path(python_file_dir).mkdir(exist_ok=True, parents=True)
Path(pbs_dir).mkdir(exist_ok=True, parents=True)

for variable in variables:
    cfg = template.replace('VARIABLE', variable)
    cfg = cfg.replace('\t', '\\t')
    pythonfilename = f'{job_name}_{variable}'
    with open(os.path.join(python_file_dir, f'{pythonfilename}.py'), 'w') as out:
        out.write(cfg)
        
    pbs = pbstemplat.replace('MEMORY', str(MEMORY)).replace('TIME', str(TIME)).replace('CONDAENVIRONMENT', CONDAENVIRONMENT).replace('JOBNAME', job_name).replace('OUTNAME', f'{pythonfilename}')
    with open(os.path.join(pbs_dir, f'{job_name}_{variable}.pbs'), 'w') as out:
        out.write(pbs)
        print(f"qsub {job_name}_{variable}.pbs")
            

