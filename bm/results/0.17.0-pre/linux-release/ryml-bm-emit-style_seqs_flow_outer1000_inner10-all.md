## emit benchmark: style_seqs_flow_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner10-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner10-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner10: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner10: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                              emit benchmark: style_seqs_flow_outer1000_inner10                              |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  314.98 |  60.28x | 5927.75% |          0.14 |       0.02x |     -98.34% |
| ryml_yaml_ievt_str               |  321.24 |  61.47x | 6047.44% |          0.13 |       0.02x |     -98.37% |
| ryml_yaml_ievt_ostream           |  185.82 |  35.56x | 3456.05% |          0.23 |       0.03x |     -97.19% |
| ryml_yaml_ievt_ofstream          |  169.92 |  32.52x | 3151.73% |          0.25 |       0.03x |     -96.92% |
| ryml_yaml_ievt_file              |  167.66 |  32.08x | 3108.44% |          0.26 |       0.03x |     -96.88% |
| ryml_yaml_ievt_str_file          |  309.34 |  59.20x | 5819.81% |          0.14 |       0.02x |     -98.31% |
| ryml_yaml_tree_str_reserve       |  322.20 |  61.66x | 6065.87% |          0.13 |       0.02x |     -98.38% |
| ryml_yaml_tree_str               |  330.06 |  63.16x | 6216.37% |          0.13 |       0.02x |     -98.42% |
| ryml_yaml_tree_ostream           |  180.04 |  34.45x | 3345.29% |          0.24 |       0.03x |     -97.10% |
| ryml_yaml_tree_ofstream          |  158.65 |  30.36x | 2936.13% |          0.27 |       0.03x |     -96.71% |
| ryml_yaml_tree_file              |  159.68 |  30.56x | 2955.74% |          0.27 |       0.03x |     -96.73% |
| ryml_yaml_tree_str_file          |  326.70 |  62.52x | 6151.97% |          0.13 |       0.02x |     -98.40% |
| ryml_yaml_ievt_nosty_str_reserve |  313.27 |  59.95x | 5894.95% |          0.14 |       0.02x |     -98.33% |
| ryml_yaml_ievt_nosty_str         |  213.60 |  40.88x | 3987.71% |          0.20 |       0.02x |     -97.55% |
| ryml_yaml_ievt_nosty_ostream     |  154.01 |  29.47x | 2847.32% |          0.28 |       0.03x |     -96.61% |
| ryml_yaml_ievt_nosty_ofstream    |  132.63 |  25.38x | 2438.09% |          0.32 |       0.04x |     -96.06% |
| ryml_yaml_ievt_nosty_file        |  135.96 |  26.02x | 2501.76% |          0.32 |       0.04x |     -96.16% |
| ryml_yaml_ievt_nosty_str_file    |  208.33 |  39.87x | 3886.80% |          0.21 |       0.03x |     -97.49% |
| ryml_yaml_tree_nosty_str_reserve |  324.48 |  62.09x | 6109.43% |          0.13 |       0.02x |     -98.39% |
| ryml_yaml_tree_nosty_str         |  174.32 |  33.36x | 3236.01% |          0.25 |       0.03x |     -97.00% |
| ryml_yaml_tree_nosty_ostream     |   94.50 |  18.08x | 1708.41% |          0.45 |       0.06x |     -94.47% |
| ryml_yaml_tree_nosty_ofstream    |   86.89 |  16.63x | 1562.84% |          0.49 |       0.06x |     -93.99% |
| ryml_yaml_tree_nosty_file        |  103.53 |  19.81x | 1881.18% |          0.41 |       0.05x |     -94.95% |
| ryml_yaml_tree_nosty_str_file    |  170.08 |  32.55x | 3154.73% |          0.25 |       0.03x |     -96.93% |
| fyaml_str_reserve                |   37.03 |   7.09x |  608.67% |          1.16 |       0.14x |     -85.89% |
| fyaml_str                        |   37.55 |   7.19x |  618.65% |          1.14 |       0.14x |     -86.09% |
| fyaml_ostream                    |   30.37 |   5.81x |  481.24% |          1.41 |       0.17x |     -82.80% |
| yamlcpp_                         |    5.23 |   1.00x |    0.00% |          8.21 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

