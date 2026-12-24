## emit benchmark: dq-tsv-sparse

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-tsv-sparse-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-tsv-sparse-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-tsv-sparse

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-tsv-sparse-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-tsv-sparse-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-tsv-sparse: MB/s](./ryml-bm-emit-dq-tsv-sparse-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-tsv-sparse-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-tsv-sparse: CPU time](./ryml-bm-emit-dq-tsv-sparse-all-cpu_time_ms.png)](./ryml-bm-emit-dq-tsv-sparse-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                        emit benchmark: dq-tsv-sparse                                        |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1079.15 |   9.22x |  822.34% |          2.03 |       0.11x |     -89.16% |
| ryml_yaml_ievt_str               | 1160.66 |   9.92x |  892.01% |          1.89 |       0.10x |     -89.92% |
| ryml_yaml_ievt_ostream           |  624.74 |   5.34x |  433.96% |          3.51 |       0.19x |     -81.27% |
| ryml_yaml_ievt_ofstream          |  524.94 |   4.49x |  348.66% |          4.18 |       0.22x |     -77.71% |
| ryml_yaml_ievt_file              |  512.67 |   4.38x |  338.17% |          4.28 |       0.23x |     -77.18% |
| ryml_yaml_ievt_str_file          | 1108.62 |   9.48x |  847.53% |          1.98 |       0.11x |     -89.45% |
| ryml_yaml_tree_str_reserve       | 1333.03 |  11.39x | 1039.33% |          1.65 |       0.09x |     -91.22% |
| ryml_yaml_tree_str               | 1426.90 |  12.20x | 1119.56% |          1.54 |       0.08x |     -91.80% |
| ryml_yaml_tree_ostream           |  657.99 |   5.62x |  462.38% |          3.34 |       0.18x |     -82.22% |
| ryml_yaml_tree_ofstream          |  513.62 |   4.39x |  338.99% |          4.27 |       0.23x |     -77.22% |
| ryml_yaml_tree_file              |  519.44 |   4.44x |  343.96% |          4.23 |       0.23x |     -77.48% |
| ryml_yaml_tree_str_file          | 1291.85 |  11.04x | 1004.14% |          1.70 |       0.09x |     -90.94% |
| ryml_yaml_ievt_nosty_str_reserve | 1072.01 |   9.16x |  816.23% |          2.05 |       0.11x |     -89.09% |
| ryml_yaml_ievt_nosty_str         | 1133.46 |   9.69x |  868.76% |          1.94 |       0.10x |     -89.68% |
| ryml_yaml_ievt_nosty_ostream     |  615.58 |   5.26x |  426.13% |          3.57 |       0.19x |     -80.99% |
| ryml_yaml_ievt_nosty_ofstream    |  526.36 |   4.50x |  349.87% |          4.17 |       0.22x |     -77.77% |
| ryml_yaml_ievt_nosty_file        |  507.92 |   4.34x |  334.11% |          4.32 |       0.23x |     -76.96% |
| ryml_yaml_ievt_nosty_str_file    | 1076.24 |   9.20x |  819.86% |          2.04 |       0.11x |     -89.13% |
| ryml_yaml_tree_nosty_str_reserve | 1329.01 |  11.36x | 1035.90% |          1.65 |       0.09x |     -91.20% |
| ryml_yaml_tree_nosty_str         | 1367.91 |  11.69x | 1069.14% |          1.60 |       0.09x |     -91.45% |
| ryml_yaml_tree_nosty_ostream     |  644.61 |   5.51x |  450.94% |          3.40 |       0.18x |     -81.85% |
| ryml_yaml_tree_nosty_ofstream    |  506.94 |   4.33x |  333.28% |          4.33 |       0.23x |     -76.92% |
| ryml_yaml_tree_nosty_file        |  510.76 |   4.37x |  336.54% |          4.30 |       0.23x |     -77.09% |
| ryml_yaml_tree_nosty_str_file    | 1265.54 |  10.82x |  981.65% |          1.73 |       0.09x |     -90.75% |
| fyaml_str_reserve                |   44.40 |   0.38x |  -62.05% |         49.43 |       2.64x |     163.51% |
| fyaml_str                        |   44.45 |   0.38x |  -62.01% |         49.38 |       2.63x |     163.23% |
| fyaml_ostream                    |   43.94 |   0.38x |  -62.44% |         49.95 |       2.66x |     166.26% |
| yamlcpp_                         |  117.00 |   1.00x |    0.00% |         18.76 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

