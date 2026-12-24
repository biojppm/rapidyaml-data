## emit benchmark: dq-prefix1

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-prefix1-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-prefix1-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-prefix1

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-prefix1-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-prefix1-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefix1: MB/s](./ryml-bm-emit-dq-prefix1-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-prefix1-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefix1: CPU time](./ryml-bm-emit-dq-prefix1-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-prefix1-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: dq-prefix1                                  |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  788.34 |  11.21x | 1021.47% |          0.79 |       0.09x |     -91.08% |
| ryml.tree         | 1314.18 |  18.70x | 1769.51% |          0.47 |       0.05x |     -94.65% |
| fyaml_str_reserve |   63.28 |   0.90x |   -9.98% |          9.83 |       1.11x |      11.09% |
| fyaml_str         |   64.40 |   0.92x |   -8.39% |          9.66 |       1.09x |       9.16% |
| fyaml_ostream     |   63.75 |   0.91x |   -9.31% |          9.75 |       1.10x |      10.26% |
| yamlcpp_          |   70.30 |   1.00x |    0.00% |          8.85 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

