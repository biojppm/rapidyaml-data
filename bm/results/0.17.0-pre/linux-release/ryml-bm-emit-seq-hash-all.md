## emit benchmark: seq-hash

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-hash-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-hash-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-hash

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-hash-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-hash-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-hash: MB/s](./ryml-bm-emit-seq-hash-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-hash-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-hash: CPU time](./ryml-bm-emit-seq-hash-all-cpu_time_ms.png)](./ryml-bm-emit-seq-hash-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: seq-hash                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1170.37 | 141.20x | 14019.67% |          0.94 |       0.01x |     -99.29% |
| ryml_yaml_ievt_str               | 1274.16 | 153.72x | 15271.82% |          0.86 |       0.01x |     -99.35% |
| ryml_yaml_ievt_ostream           | 1001.49 | 120.82x | 11982.27% |          1.09 |       0.01x |     -99.17% |
| ryml_yaml_ievt_ofstream          |  897.57 | 108.29x | 10728.50% |          1.22 |       0.01x |     -99.08% |
| ryml_yaml_ievt_file              |  897.23 | 108.24x | 10724.35% |          1.22 |       0.01x |     -99.08% |
| ryml_yaml_ievt_str_file          | 1162.12 | 140.20x | 13920.08% |          0.94 |       0.01x |     -99.29% |
| ryml_yaml_tree_str_reserve       | 1340.65 | 161.74x | 16073.92% |          0.82 |       0.01x |     -99.38% |
| ryml_yaml_tree_str               | 1408.22 | 169.89x | 16889.15% |          0.78 |       0.01x |     -99.41% |
| ryml_yaml_tree_ostream           |  963.52 | 116.24x | 11524.08% |          1.14 |       0.01x |     -99.14% |
| ryml_yaml_tree_ofstream          |  895.33 | 108.01x | 10701.43% |          1.22 |       0.01x |     -99.07% |
| ryml_yaml_tree_file              |  987.49 | 119.13x | 11813.38% |          1.11 |       0.01x |     -99.16% |
| ryml_yaml_tree_str_file          | 1259.25 | 151.92x | 15091.86% |          0.87 |       0.01x |     -99.34% |
| ryml_yaml_ievt_nosty_str_reserve | 1166.99 | 140.79x | 13978.83% |          0.94 |       0.01x |     -99.29% |
| ryml_yaml_ievt_nosty_str         |  463.60 |  55.93x |  5492.98% |          2.36 |       0.02x |     -98.21% |
| ryml_yaml_ievt_nosty_ostream     |  408.63 |  49.30x |  4829.77% |          2.68 |       0.02x |     -97.97% |
| ryml_yaml_ievt_nosty_ofstream    |  399.46 |  48.19x |  4719.23% |          2.74 |       0.02x |     -97.92% |
| ryml_yaml_ievt_nosty_file        |  393.30 |  47.45x |  4644.86% |          2.79 |       0.02x |     -97.89% |
| ryml_yaml_ievt_nosty_str_file    |  446.86 |  53.91x |  5291.04% |          2.45 |       0.02x |     -98.15% |
| ryml_yaml_tree_nosty_str_reserve | 1342.57 | 161.97x | 16097.11% |          0.82 |       0.01x |     -99.38% |
| ryml_yaml_tree_nosty_str         |  446.74 |  53.90x |  5289.58% |          2.45 |       0.02x |     -98.14% |
| ryml_yaml_tree_nosty_ostream     |  402.67 |  48.58x |  4757.96% |          2.72 |       0.02x |     -97.94% |
| ryml_yaml_tree_nosty_ofstream    |  394.81 |  47.63x |  4663.04% |          2.78 |       0.02x |     -97.90% |
| ryml_yaml_tree_nosty_file        |  397.86 |  48.00x |  4699.89% |          2.76 |       0.02x |     -97.92% |
| ryml_yaml_tree_nosty_str_file    |  433.19 |  52.26x |  5126.14% |          2.53 |       0.02x |     -98.09% |
| fyaml_str_reserve                |   41.13 |   4.96x |   396.22% |         26.65 |       0.20x |     -79.85% |
| fyaml_str                        |   41.08 |   4.96x |   395.62% |         26.68 |       0.20x |     -79.82% |
| fyaml_ostream                    |   40.23 |   4.85x |   385.30% |         27.25 |       0.21x |     -79.39% |
| yamlcpp_                         |    8.29 |   1.00x |     0.00% |        132.25 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

