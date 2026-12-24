## emit benchmark: style_seqs_blck_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_blck_outer1000_inner10-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_blck_outer1000_inner10-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_blck_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner10: MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner10: CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                              emit benchmark: style_seqs_blck_outer1000_inner10                              |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  489.58 |  45.54x | 4454.36% |          0.16 |       0.02x |     -97.80% |
| ryml_yaml_ievt_str               |  498.85 |  46.41x | 4540.64% |          0.16 |       0.02x |     -97.85% |
| ryml_yaml_ievt_ostream           |  207.08 |  19.26x | 1826.42% |          0.38 |       0.05x |     -94.81% |
| ryml_yaml_ievt_ofstream          |  201.74 |  18.77x | 1776.75% |          0.39 |       0.05x |     -94.67% |
| ryml_yaml_ievt_file              |  240.40 |  22.36x | 2136.39% |          0.33 |       0.04x |     -95.53% |
| ryml_yaml_ievt_str_file          |  481.29 |  44.77x | 4377.24% |          0.16 |       0.02x |     -97.77% |
| ryml_yaml_tree_str_reserve       |  453.50 |  42.19x | 4118.72% |          0.17 |       0.02x |     -97.63% |
| ryml_yaml_tree_str               |  460.56 |  42.84x | 4184.40% |          0.17 |       0.02x |     -97.67% |
| ryml_yaml_tree_ostream           |  212.21 |  19.74x | 1874.07% |          0.37 |       0.05x |     -94.93% |
| ryml_yaml_tree_ofstream          |  196.24 |  18.26x | 1725.51% |          0.40 |       0.05x |     -94.52% |
| ryml_yaml_tree_file              |  246.15 |  22.90x | 2189.85% |          0.32 |       0.04x |     -95.63% |
| ryml_yaml_tree_str_file          |  444.18 |  41.32x | 4032.04% |          0.18 |       0.02x |     -97.58% |
| ryml_yaml_ievt_nosty_str_reserve |  485.43 |  45.16x | 4415.75% |          0.16 |       0.02x |     -97.79% |
| ryml_yaml_ievt_nosty_str         |  337.82 |  31.43x | 3042.61% |          0.23 |       0.03x |     -96.82% |
| ryml_yaml_ievt_nosty_ostream     |  180.29 |  16.77x | 1577.21% |          0.44 |       0.06x |     -94.04% |
| ryml_yaml_ievt_nosty_ofstream    |  169.50 |  15.77x | 1476.78% |          0.47 |       0.06x |     -93.66% |
| ryml_yaml_ievt_nosty_file        |  195.19 |  18.16x | 1715.76% |          0.40 |       0.06x |     -94.49% |
| ryml_yaml_ievt_nosty_str_file    |  333.28 |  31.00x | 3000.37% |          0.24 |       0.03x |     -96.77% |
| ryml_yaml_tree_nosty_str_reserve |  452.67 |  42.11x | 4111.05% |          0.17 |       0.02x |     -97.63% |
| ryml_yaml_tree_nosty_str         |  332.38 |  30.92x | 2991.96% |          0.24 |       0.03x |     -96.77% |
| ryml_yaml_tree_nosty_ostream     |  179.94 |  16.74x | 1573.91% |          0.44 |       0.06x |     -94.03% |
| ryml_yaml_tree_nosty_ofstream    |  166.11 |  15.45x | 1445.26% |          0.47 |       0.06x |     -93.53% |
| ryml_yaml_tree_nosty_file        |  197.11 |  18.34x | 1733.67% |          0.40 |       0.05x |     -94.55% |
| ryml_yaml_tree_nosty_str_file    |  324.72 |  30.21x | 2920.77% |          0.24 |       0.03x |     -96.69% |
| fyaml_str_reserve                |   34.52 |   3.21x |  221.15% |          2.29 |       0.31x |     -68.86% |
| fyaml_str                        |   34.38 |   3.20x |  219.85% |          2.29 |       0.31x |     -68.74% |
| fyaml_ostream                    |   30.94 |   2.88x |  187.81% |          2.55 |       0.35x |     -65.25% |
| yamlcpp_                         |   10.75 |   1.00x |    0.00% |          7.34 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

