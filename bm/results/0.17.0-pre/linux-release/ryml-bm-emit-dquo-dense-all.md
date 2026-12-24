## emit benchmark: dquo-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dquo-dense-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dquo-dense-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dquo-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dquo-dense-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dquo-dense-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dquo-dense: MB/s](./ryml-bm-emit-dquo-dense-all-mega_bytes_per_second.png)](./ryml-bm-emit-dquo-dense-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dquo-dense: CPU time](./ryml-bm-emit-dquo-dense-all-cpu_time_ms.png)](./ryml-bm-emit-dquo-dense-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: dquo-dense                                         |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  492.50 |   7.80x |  679.55% |          1.46 |       0.13x |     -87.17% |
| ryml_yaml_ievt_str               |  512.82 |   8.12x |  711.72% |          1.40 |       0.12x |     -87.68% |
| ryml_yaml_ievt_ostream           |  204.78 |   3.24x |  224.13% |          3.51 |       0.31x |     -69.15% |
| ryml_yaml_ievt_ofstream          |  202.48 |   3.20x |  220.50% |          3.55 |       0.31x |     -68.80% |
| ryml_yaml_ievt_file              |  316.97 |   5.02x |  401.71% |          2.27 |       0.20x |     -80.07% |
| ryml_yaml_ievt_str_file          |  495.13 |   7.84x |  683.71% |          1.45 |       0.13x |     -87.24% |
| ryml_yaml_tree_str_reserve       |  511.16 |   8.09x |  709.09% |          1.41 |       0.12x |     -87.64% |
| ryml_yaml_tree_str               |  515.69 |   8.16x |  716.25% |          1.39 |       0.12x |     -87.75% |
| ryml_yaml_tree_ostream           |  206.50 |   3.27x |  226.86% |          3.48 |       0.31x |     -69.41% |
| ryml_yaml_tree_ofstream          |  203.18 |   3.22x |  221.60% |          3.54 |       0.31x |     -68.91% |
| ryml_yaml_tree_file              |  314.28 |   4.97x |  397.45% |          2.29 |       0.20x |     -79.90% |
| ryml_yaml_tree_str_file          |  496.33 |   7.86x |  685.62% |          1.45 |       0.13x |     -87.27% |
| ryml_yaml_ievt_nosty_str_reserve |  491.97 |   7.79x |  678.71% |          1.46 |       0.13x |     -87.16% |
| ryml_yaml_ievt_nosty_str         |  957.44 |  15.15x | 1415.47% |          0.75 |       0.07x |     -93.40% |
| ryml_yaml_ievt_nosty_ostream     |  726.48 |  11.50x | 1049.90% |          0.99 |       0.09x |     -91.30% |
| ryml_yaml_ievt_nosty_ofstream    |  662.44 |  10.49x |  948.54% |          1.09 |       0.10x |     -90.46% |
| ryml_yaml_ievt_nosty_file        |  720.53 |  11.40x | 1040.48% |          1.00 |       0.09x |     -91.23% |
| ryml_yaml_ievt_nosty_str_file    |  939.60 |  14.87x | 1387.23% |          0.77 |       0.07x |     -93.28% |
| ryml_yaml_tree_nosty_str_reserve |  507.80 |   8.04x |  703.77% |          1.42 |       0.12x |     -87.56% |
| ryml_yaml_tree_nosty_str         |  929.48 |  14.71x | 1371.22% |          0.77 |       0.07x |     -93.20% |
| ryml_yaml_tree_nosty_ostream     |  823.26 |  13.03x | 1203.10% |          0.87 |       0.08x |     -92.33% |
| ryml_yaml_tree_nosty_ofstream    |  763.78 |  12.09x | 1108.95% |          0.94 |       0.08x |     -91.73% |
| ryml_yaml_tree_nosty_file        |  813.46 |  12.88x | 1187.58% |          0.88 |       0.08x |     -92.23% |
| ryml_yaml_tree_nosty_str_file    |  897.29 |  14.20x | 1320.28% |          0.80 |       0.07x |     -92.96% |
| fyaml_str_reserve                |   41.77 |   0.66x |  -33.88% |         17.21 |       1.51x |      51.25% |
| fyaml_str                        |   42.49 |   0.67x |  -32.74% |         16.92 |       1.49x |      48.68% |
| fyaml_ostream                    |   41.96 |   0.66x |  -33.58% |         17.13 |       1.51x |      50.55% |
| yamlcpp_                         |   63.18 |   1.00x |    0.00% |         11.38 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

