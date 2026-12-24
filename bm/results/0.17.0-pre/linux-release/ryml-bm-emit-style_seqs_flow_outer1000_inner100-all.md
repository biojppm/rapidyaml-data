## emit benchmark: style_seqs_flow_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner100-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner100-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner100: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner100: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                              emit benchmark: style_seqs_flow_outer1000_inner100                             |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  350.58 |  72.85x | 7184.76% |          1.12 |       0.01x |     -98.63% |
| ryml_yaml_ievt_str               |  360.09 |  74.82x | 7382.45% |          1.09 |       0.01x |     -98.66% |
| ryml_yaml_ievt_ostream           |  207.49 |  43.12x | 4211.58% |          1.89 |       0.02x |     -97.68% |
| ryml_yaml_ievt_ofstream          |  183.82 |  38.20x | 3719.56% |          2.14 |       0.03x |     -97.38% |
| ryml_yaml_ievt_file              |  184.58 |  38.35x | 3735.45% |          2.13 |       0.03x |     -97.39% |
| ryml_yaml_ievt_str_file          |  352.09 |  73.16x | 7216.15% |          1.12 |       0.01x |     -98.63% |
| ryml_yaml_tree_str_reserve       |  377.19 |  78.38x | 7737.70% |          1.04 |       0.01x |     -98.72% |
| ryml_yaml_tree_str               |  383.73 |  79.74x | 7873.60% |          1.02 |       0.01x |     -98.75% |
| ryml_yaml_tree_ostream           |  202.77 |  42.13x | 4113.41% |          1.94 |       0.02x |     -97.63% |
| ryml_yaml_tree_ofstream          |  177.43 |  36.87x | 3586.87% |          2.21 |       0.03x |     -97.29% |
| ryml_yaml_tree_file              |  174.37 |  36.23x | 3523.36% |          2.25 |       0.03x |     -97.24% |
| ryml_yaml_tree_str_file          |  375.40 |  78.00x | 7700.48% |          1.05 |       0.01x |     -98.72% |
| ryml_yaml_ievt_nosty_str_reserve |  349.82 |  72.69x | 7169.03% |          1.12 |       0.01x |     -98.62% |
| ryml_yaml_ievt_nosty_str         |  224.14 |  46.57x | 4557.42% |          1.75 |       0.02x |     -97.85% |
| ryml_yaml_ievt_nosty_ostream     |  163.19 |  33.91x | 3290.96% |          2.41 |       0.03x |     -97.05% |
| ryml_yaml_ievt_nosty_ofstream    |  138.93 |  28.87x | 2786.87% |          2.83 |       0.03x |     -96.54% |
| ryml_yaml_ievt_nosty_file        |  138.74 |  28.83x | 2782.98% |          2.83 |       0.03x |     -96.53% |
| ryml_yaml_ievt_nosty_str_file    |  220.27 |  45.77x | 4477.14% |          1.78 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_str_reserve |  378.49 |  78.65x | 7764.85% |          1.04 |       0.01x |     -98.73% |
| ryml_yaml_tree_nosty_str         |  180.13 |  37.43x | 3642.91% |          2.18 |       0.03x |     -97.33% |
| ryml_yaml_tree_nosty_ostream     |   92.97 |  19.32x | 1831.91% |          4.23 |       0.05x |     -94.82% |
| ryml_yaml_tree_nosty_ofstream    |   85.49 |  17.76x | 1676.44% |          4.60 |       0.06x |     -94.37% |
| ryml_yaml_tree_nosty_file        |  103.23 |  21.45x | 2045.02% |          3.81 |       0.05x |     -95.34% |
| ryml_yaml_tree_nosty_str_file    |  174.39 |  36.24x | 3523.69% |          2.25 |       0.03x |     -97.24% |
| fyaml_str_reserve                |   35.57 |   7.39x |  639.22% |         11.05 |       0.14x |     -86.47% |
| fyaml_str                        |   35.30 |   7.34x |  633.55% |         11.13 |       0.14x |     -86.37% |
| fyaml_ostream                    |   29.60 |   6.15x |  515.15% |         13.28 |       0.16x |     -83.74% |
| yamlcpp_                         |    4.81 |   1.00x |    0.00% |         81.66 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

