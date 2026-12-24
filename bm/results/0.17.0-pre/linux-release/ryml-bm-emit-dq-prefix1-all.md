## emit benchmark: dq-prefix1

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-prefix1-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-prefix1-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-prefix1

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-prefix1-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-prefix1-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefix1: MB/s](./ryml-bm-emit-dq-prefix1-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-prefix1-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefix1: CPU time](./ryml-bm-emit-dq-prefix1-all-cpu_time_ms.png)](./ryml-bm-emit-dq-prefix1-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: dq-prefix1                                         |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  788.34 |  11.21x | 1021.47% |          0.79 |       0.09x |     -91.08% |
| ryml_yaml_ievt_str               |  839.72 |  11.95x | 1094.55% |          0.74 |       0.08x |     -91.63% |
| ryml_yaml_ievt_ostream           |  781.51 |  11.12x | 1011.75% |          0.80 |       0.09x |     -91.01% |
| ryml_yaml_ievt_ofstream          | 1121.01 |  15.95x | 1494.71% |          0.55 |       0.06x |     -93.73% |
| ryml_yaml_ievt_file              |  738.67 |  10.51x |  950.81% |          0.84 |       0.10x |     -90.48% |
| ryml_yaml_ievt_str_file          |  798.70 |  11.36x | 1036.20% |          0.78 |       0.09x |     -91.20% |
| ryml_yaml_tree_str_reserve       | 1314.18 |  18.70x | 1769.51% |          0.47 |       0.05x |     -94.65% |
| ryml_yaml_tree_str               | 1379.64 |  19.63x | 1862.63% |          0.45 |       0.05x |     -94.90% |
| ryml_yaml_tree_ostream           |  790.16 |  11.24x | 1024.05% |          0.79 |       0.09x |     -91.10% |
| ryml_yaml_tree_ofstream          |  747.06 |  10.63x |  962.74% |          0.83 |       0.09x |     -90.59% |
| ryml_yaml_tree_file              |  738.80 |  10.51x |  951.00% |          0.84 |       0.10x |     -90.49% |
| ryml_yaml_tree_str_file          | 1272.81 |  18.11x | 1710.66% |          0.49 |       0.06x |     -94.48% |
| ryml_yaml_ievt_nosty_str_reserve |  763.05 |  10.85x |  985.49% |          0.82 |       0.09x |     -90.79% |
| ryml_yaml_ievt_nosty_str         |  815.50 |  11.60x | 1060.10% |          0.76 |       0.09x |     -91.38% |
| ryml_yaml_ievt_nosty_ostream     |  766.44 |  10.90x |  990.31% |          0.81 |       0.09x |     -90.83% |
| ryml_yaml_ievt_nosty_ofstream    | 1046.42 |  14.89x | 1388.60% |          0.59 |       0.07x |     -93.28% |
| ryml_yaml_ievt_nosty_file        |  701.31 |   9.98x |  897.66% |          0.89 |       0.10x |     -89.98% |
| ryml_yaml_ievt_nosty_str_file    |  794.33 |  11.30x | 1029.98% |          0.78 |       0.09x |     -91.15% |
| ryml_yaml_tree_nosty_str_reserve | 1254.23 |  17.84x | 1684.22% |          0.50 |       0.06x |     -94.40% |
| ryml_yaml_tree_nosty_str         | 1315.34 |  18.71x | 1771.16% |          0.47 |       0.05x |     -94.66% |
| ryml_yaml_tree_nosty_ostream     |  753.95 |  10.73x |  972.55% |          0.82 |       0.09x |     -90.68% |
| ryml_yaml_tree_nosty_ofstream    |  725.25 |  10.32x |  931.72% |          0.86 |       0.10x |     -90.31% |
| ryml_yaml_tree_nosty_file        |  727.00 |  10.34x |  934.21% |          0.86 |       0.10x |     -90.33% |
| ryml_yaml_tree_nosty_str_file    | 1241.77 |  17.66x | 1666.50% |          0.50 |       0.06x |     -94.34% |
| fyaml_str_reserve                |   63.28 |   0.90x |   -9.98% |          9.83 |       1.11x |      11.09% |
| fyaml_str                        |   64.40 |   0.92x |   -8.39% |          9.66 |       1.09x |       9.16% |
| fyaml_ostream                    |   63.75 |   0.91x |   -9.31% |          9.75 |       1.10x |      10.26% |
| yamlcpp_                         |   70.30 |   1.00x |    0.00% |          8.85 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

