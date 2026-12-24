## emit benchmark: travis

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-travis-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-travis-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: travis

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-travis-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-travis-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-travis: MB/s](./ryml-bm-emit-travis-all-mega_bytes_per_second.png)](./ryml-bm-emit-travis-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-travis: CPU time](./ryml-bm-emit-travis-all-cpu_time_ms.png)](./ryml-bm-emit-travis-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                            emit benchmark: travis                                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1250.23 | 106.87x | 10586.88% |          0.00 |       0.01x |     -99.06% |
| ryml_yaml_ievt_str               | 1259.42 | 107.65x | 10665.42% |          0.00 |       0.01x |     -99.07% |
| ryml_yaml_ievt_ostream           |  781.30 |  66.79x |  6578.52% |          0.01 |       0.01x |     -98.50% |
| ryml_yaml_ievt_ofstream          |  669.50 |  57.23x |  5622.78% |          0.01 |       0.02x |     -98.25% |
| ryml_yaml_ievt_file              |  742.82 |  63.50x |  6249.54% |          0.01 |       0.02x |     -98.43% |
| ryml_yaml_ievt_str_file          | 1071.04 |  91.55x |  9055.17% |          0.00 |       0.01x |     -98.91% |
| ryml_yaml_tree_str_reserve       | 1546.21 | 132.17x | 13116.83% |          0.00 |       0.01x |     -99.24% |
| ryml_yaml_tree_str               | 1577.76 | 134.87x | 13386.52% |          0.00 |       0.01x |     -99.26% |
| ryml_yaml_tree_ostream           |  772.59 |  66.04x |  6503.99% |          0.01 |       0.02x |     -98.49% |
| ryml_yaml_tree_ofstream          |  702.51 |  60.05x |  5904.97% |          0.01 |       0.02x |     -98.33% |
| ryml_yaml_tree_file              |  836.14 |  71.47x |  7047.28% |          0.00 |       0.01x |     -98.60% |
| ryml_yaml_tree_str_file          | 1290.46 | 110.31x | 10930.71% |          0.00 |       0.01x |     -99.09% |
| ryml_yaml_ievt_nosty_str_reserve | 1249.73 | 106.83x | 10582.59% |          0.00 |       0.01x |     -99.06% |
| ryml_yaml_ievt_nosty_str         |  787.29 |  67.30x |  6629.70% |          0.01 |       0.01x |     -98.51% |
| ryml_yaml_ievt_nosty_ostream     |  560.82 |  47.94x |  4693.81% |          0.01 |       0.02x |     -97.91% |
| ryml_yaml_ievt_nosty_ofstream    |  503.60 |  43.05x |  4204.75% |          0.01 |       0.02x |     -97.68% |
| ryml_yaml_ievt_nosty_file        |  527.44 |  45.09x |  4408.52% |          0.01 |       0.02x |     -97.78% |
| ryml_yaml_ievt_nosty_str_file    |  705.60 |  60.31x |  5931.43% |          0.01 |       0.02x |     -98.34% |
| ryml_yaml_tree_nosty_str_reserve | 1551.28 | 132.60x | 13160.18% |          0.00 |       0.01x |     -99.25% |
| ryml_yaml_tree_nosty_str         |  907.00 |  77.53x |  7652.98% |          0.00 |       0.01x |     -98.71% |
| ryml_yaml_tree_nosty_ostream     |  568.34 |  48.58x |  4758.09% |          0.01 |       0.02x |     -97.94% |
| ryml_yaml_tree_nosty_ofstream    |  531.20 |  45.41x |  4440.69% |          0.01 |       0.02x |     -97.80% |
| ryml_yaml_tree_nosty_file        |  582.74 |  49.81x |  4881.23% |          0.01 |       0.02x |     -97.99% |
| ryml_yaml_tree_nosty_str_file    |  800.32 |  68.41x |  6741.03% |          0.01 |       0.01x |     -98.54% |
| fyaml_str_reserve                |   66.08 |   5.65x |   464.82% |          0.06 |       0.18x |     -82.30% |
| fyaml_str                        |   65.93 |   5.64x |   463.54% |          0.06 |       0.18x |     -82.26% |
| fyaml_ostream                    |   63.17 |   5.40x |   439.94% |          0.06 |       0.19x |     -81.48% |
| yamlcpp_                         |   11.70 |   1.00x |     0.00% |          0.35 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

