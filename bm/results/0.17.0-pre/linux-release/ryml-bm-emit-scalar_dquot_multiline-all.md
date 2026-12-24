## emit benchmark: scalar_dquot_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_dquot_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_dquot_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_dquot_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_dquot_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_dquot_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_dquot_multiline: MB/s](./ryml-bm-emit-scalar_dquot_multiline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_dquot_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_dquot_multiline: CPU time](./ryml-bm-emit-scalar_dquot_multiline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_dquot_multiline-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                    emit benchmark: scalar_dquot_multiline                                   |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  720.95 |  74.76x | 7376.35% |          0.10 |       0.01x |     -98.66% |
| ryml_yaml_ievt_str               |  756.96 |  78.50x | 7749.86% |          0.10 |       0.01x |     -98.73% |
| ryml_yaml_ievt_ostream           |  684.49 |  70.98x | 6998.28% |          0.11 |       0.01x |     -98.59% |
| ryml_yaml_ievt_ofstream          |  613.96 |  63.67x | 6266.84% |          0.12 |       0.02x |     -98.43% |
| ryml_yaml_ievt_file              |  667.96 |  69.27x | 6826.86% |          0.11 |       0.01x |     -98.56% |
| ryml_yaml_ievt_str_file          |  730.45 |  75.75x | 7474.90% |          0.10 |       0.01x |     -98.68% |
| ryml_yaml_tree_str_reserve       |  689.09 |  71.46x | 7045.98% |          0.10 |       0.01x |     -98.60% |
| ryml_yaml_tree_str               |  705.87 |  73.20x | 7220.05% |          0.10 |       0.01x |     -98.63% |
| ryml_yaml_tree_ostream           |  890.68 |  92.36x | 9136.50% |          0.08 |       0.01x |     -98.92% |
| ryml_yaml_tree_ofstream          |  808.27 |  83.82x | 8281.94% |          0.09 |       0.01x |     -98.81% |
| ryml_yaml_tree_file              |  669.83 |  69.46x | 6846.24% |          0.11 |       0.01x |     -98.56% |
| ryml_yaml_tree_str_file          |  683.64 |  70.90x | 6989.51% |          0.11 |       0.01x |     -98.59% |
| ryml_yaml_ievt_nosty_str_reserve |  724.16 |  75.10x | 7409.66% |          0.10 |       0.01x |     -98.67% |
| ryml_yaml_ievt_nosty_str         |  833.67 |  86.45x | 8545.32% |          0.09 |       0.01x |     -98.84% |
| ryml_yaml_ievt_nosty_ostream     |  840.03 |  87.11x | 8611.25% |          0.09 |       0.01x |     -98.85% |
| ryml_yaml_ievt_nosty_ofstream    |  762.11 |  79.03x | 7803.22% |          0.09 |       0.01x |     -98.73% |
| ryml_yaml_ievt_nosty_file        |  729.04 |  75.60x | 7460.33% |          0.10 |       0.01x |     -98.68% |
| ryml_yaml_ievt_nosty_str_file    |  801.80 |  83.15x | 8214.85% |          0.09 |       0.01x |     -98.80% |
| ryml_yaml_tree_nosty_str_reserve |  688.08 |  71.35x | 7035.49% |          0.10 |       0.01x |     -98.60% |
| ryml_yaml_tree_nosty_str         |  881.55 |  91.42x | 9041.86% |          0.08 |       0.01x |     -98.91% |
| ryml_yaml_tree_nosty_ostream     |  887.25 |  92.01x | 9100.93% |          0.08 |       0.01x |     -98.91% |
| ryml_yaml_tree_nosty_ofstream    |  825.30 |  85.58x | 8458.49% |          0.09 |       0.01x |     -98.83% |
| ryml_yaml_tree_nosty_file        |  785.19 |  81.43x | 8042.55% |          0.09 |       0.01x |     -98.77% |
| ryml_yaml_tree_nosty_str_file    |  849.53 |  88.10x | 8709.83% |          0.08 |       0.01x |     -98.86% |
| fyaml_str_reserve                |   47.32 |   4.91x |  390.70% |          1.53 |       0.20x |     -79.62% |
| fyaml_str                        |   47.38 |   4.91x |  391.34% |          1.52 |       0.20x |     -79.65% |
| fyaml_ostream                    |   47.16 |   4.89x |  389.01% |          1.53 |       0.20x |     -79.55% |
| yamlcpp_                         |    9.64 |   1.00x |    0.00% |          7.49 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

