## emit benchmark: dq-crlf-pure

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-crlf-pure-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-crlf-pure-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-crlf-pure

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-crlf-pure-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-crlf-pure-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-crlf-pure: MB/s](./ryml-bm-emit-dq-crlf-pure-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-crlf-pure-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-crlf-pure: CPU time](./ryml-bm-emit-dq-crlf-pure-all-cpu_time_ms.png)](./ryml-bm-emit-dq-crlf-pure-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: dq-crlf-pure                                        |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  760.87 |   5.19x |  419.43% |          1.62 |       0.19x |     -80.75% |
| ryml_yaml_ievt_str               |  807.46 |   5.51x |  451.24% |          1.53 |       0.18x |     -81.86% |
| ryml_yaml_ievt_ostream           |  223.76 |   1.53x |   52.75% |          5.52 |       0.65x |     -34.54% |
| ryml_yaml_ievt_ofstream          |  175.79 |   1.20x |   20.01% |          7.02 |       0.83x |     -16.67% |
| ryml_yaml_ievt_file              |  173.17 |   1.18x |   18.22% |          7.13 |       0.85x |     -15.41% |
| ryml_yaml_ievt_str_file          |  762.29 |   5.20x |  420.40% |          1.62 |       0.19x |     -80.78% |
| ryml_yaml_tree_str_reserve       |  782.60 |   5.34x |  434.27% |          1.58 |       0.19x |     -81.28% |
| ryml_yaml_tree_str               |  802.81 |   5.48x |  448.06% |          1.54 |       0.18x |     -81.75% |
| ryml_yaml_tree_ostream           |  231.03 |   1.58x |   57.72% |          5.34 |       0.63x |     -36.60% |
| ryml_yaml_tree_ofstream          |  170.64 |   1.16x |   16.49% |          7.23 |       0.86x |     -14.16% |
| ryml_yaml_tree_file              |  171.40 |   1.17x |   17.01% |          7.20 |       0.85x |     -14.54% |
| ryml_yaml_tree_str_file          |  755.84 |   5.16x |  415.99% |          1.63 |       0.19x |     -80.62% |
| ryml_yaml_ievt_nosty_str_reserve |  767.66 |   5.24x |  424.06% |          1.61 |       0.19x |     -80.92% |
| ryml_yaml_ievt_nosty_str         |  808.70 |   5.52x |  452.08% |          1.53 |       0.18x |     -81.89% |
| ryml_yaml_ievt_nosty_ostream     |  228.39 |   1.56x |   55.92% |          5.40 |       0.64x |     -35.86% |
| ryml_yaml_ievt_nosty_ofstream    |  175.91 |   1.20x |   20.09% |          7.02 |       0.83x |     -16.73% |
| ryml_yaml_ievt_nosty_file        |  170.03 |   1.16x |   16.07% |          7.26 |       0.86x |     -13.85% |
| ryml_yaml_ievt_nosty_str_file    |  758.69 |   5.18x |  417.94% |          1.63 |       0.19x |     -80.69% |
| ryml_yaml_tree_nosty_str_reserve |  781.55 |   5.34x |  433.55% |          1.58 |       0.19x |     -81.26% |
| ryml_yaml_tree_nosty_str         |  800.29 |   5.46x |  446.34% |          1.54 |       0.18x |     -81.70% |
| ryml_yaml_tree_nosty_ostream     |  230.11 |   1.57x |   57.09% |          5.36 |       0.64x |     -36.34% |
| ryml_yaml_tree_nosty_ofstream    |  170.75 |   1.17x |   16.57% |          7.23 |       0.86x |     -14.21% |
| ryml_yaml_tree_nosty_file        |  171.29 |   1.17x |   16.94% |          7.20 |       0.86x |     -14.48% |
| ryml_yaml_tree_nosty_str_file    |  750.52 |   5.12x |  412.36% |          1.64 |       0.20x |     -80.48% |
| fyaml_str_reserve                |   50.39 |   0.34x |  -65.60% |         24.49 |       2.91x |     190.69% |
| fyaml_str                        |   50.24 |   0.34x |  -65.71% |         24.57 |       2.92x |     191.59% |
| fyaml_ostream                    |   49.95 |   0.34x |  -65.90% |         24.71 |       2.93x |     193.27% |
| yamlcpp_                         |  146.48 |   1.00x |    0.00% |          8.42 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

