## emit benchmark: seq-c256

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-c256-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-c256-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-c256

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-c256-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-c256-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c256: MB/s](./ryml-bm-emit-seq-c256-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-c256-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c256: CPU time](./ryml-bm-emit-seq-c256-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-c256-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: seq-c256                                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1560.21 | 189.41x | 18841.10% |          0.50 |       0.01x |     -99.47% |
| ryml.tree         | 2132.63 | 258.90x | 25790.24% |          0.36 |       0.00x |     -99.61% |
| fyaml_str_reserve |   44.42 |   5.39x |   439.31% |         17.49 |       0.19x |     -81.46% |
| fyaml_str         |   44.60 |   5.42x |   441.50% |         17.42 |       0.18x |     -81.53% |
| fyaml_ostream     |   43.88 |   5.33x |   432.75% |         17.71 |       0.19x |     -81.23% |
| yamlcpp_          |    8.24 |   1.00x |     0.00% |         94.33 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

