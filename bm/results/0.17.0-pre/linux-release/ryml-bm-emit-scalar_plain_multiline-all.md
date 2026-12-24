## emit benchmark: scalar_plain_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_plain_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_plain_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_plain_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_plain_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_plain_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_plain_multiline: MB/s](./ryml-bm-emit-scalar_plain_multiline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_plain_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_plain_multiline: CPU time](./ryml-bm-emit-scalar_plain_multiline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_plain_multiline-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                    emit benchmark: scalar_plain_multiline                                    |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1922.94 | 215.39x | 21438.98% |          0.04 |       0.00x |     -99.54% |
| ryml_yaml_ievt_str               | 2117.01 | 237.13x | 23612.80% |          0.03 |       0.00x |     -99.58% |
| ryml_yaml_ievt_ostream           | 2404.24 | 269.30x | 26830.03% |          0.03 |       0.00x |     -99.63% |
| ryml_yaml_ievt_ofstream          | 2043.56 | 228.90x | 22790.09% |          0.04 |       0.00x |     -99.56% |
| ryml_yaml_ievt_file              | 1651.20 | 184.95x | 18395.17% |          0.04 |       0.01x |     -99.46% |
| ryml_yaml_ievt_str_file          | 1923.16 | 215.41x | 21441.38% |          0.04 |       0.00x |     -99.54% |
| ryml_yaml_tree_str_reserve       | 2608.90 | 292.22x | 29122.46% |          0.03 |       0.00x |     -99.66% |
| ryml_yaml_tree_str               | 2842.03 | 318.34x | 31733.72% |          0.03 |       0.00x |     -99.69% |
| ryml_yaml_tree_ostream           | 2444.28 | 273.78x | 27278.49% |          0.03 |       0.00x |     -99.63% |
| ryml_yaml_tree_ofstream          | 2073.80 | 232.29x | 23128.73% |          0.03 |       0.00x |     -99.57% |
| ryml_yaml_tree_file              | 2041.35 | 228.65x | 22765.27% |          0.04 |       0.00x |     -99.56% |
| ryml_yaml_tree_str_file          | 2477.32 | 277.49x | 27648.56% |          0.03 |       0.00x |     -99.64% |
| ryml_yaml_ievt_nosty_str_reserve | 1854.25 | 207.70x | 20669.58% |          0.04 |       0.00x |     -99.52% |
| ryml_yaml_ievt_nosty_str         |  886.48 |  99.29x |  9829.46% |          0.08 |       0.01x |     -98.99% |
| ryml_yaml_ievt_nosty_ostream     |  933.38 | 104.55x | 10354.85% |          0.08 |       0.01x |     -99.04% |
| ryml_yaml_ievt_nosty_ofstream    |  862.52 |  96.61x |  9561.12% |          0.08 |       0.01x |     -98.96% |
| ryml_yaml_ievt_nosty_file        |  787.32 |  88.19x |  8718.81% |          0.09 |       0.01x |     -98.87% |
| ryml_yaml_ievt_nosty_str_file    |  848.20 |  95.01x |  9400.69% |          0.08 |       0.01x |     -98.95% |
| ryml_yaml_tree_nosty_str_reserve | 2609.56 | 292.30x | 29129.81% |          0.03 |       0.00x |     -99.66% |
| ryml_yaml_tree_nosty_str         |  990.21 | 110.91x | 10991.43% |          0.07 |       0.01x |     -99.10% |
| ryml_yaml_tree_nosty_ostream     |  930.31 | 104.20x | 10320.47% |          0.08 |       0.01x |     -99.04% |
| ryml_yaml_tree_nosty_ofstream    |  873.00 |  97.79x |  9678.58% |          0.08 |       0.01x |     -98.98% |
| ryml_yaml_tree_nosty_file        |  868.67 |  97.30x |  9629.99% |          0.08 |       0.01x |     -98.97% |
| ryml_yaml_tree_nosty_str_file    |  940.98 | 105.40x | 10439.94% |          0.08 |       0.01x |     -99.05% |
| fyaml_str_reserve                |   52.98 |   5.93x |   493.42% |          1.36 |       0.17x |     -83.15% |
| fyaml_str                        |   52.83 |   5.92x |   491.73% |          1.36 |       0.17x |     -83.10% |
| fyaml_ostream                    |   52.75 |   5.91x |   490.87% |          1.37 |       0.17x |     -83.08% |
| yamlcpp_                         |    8.93 |   1.00x |     0.00% |          8.07 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

