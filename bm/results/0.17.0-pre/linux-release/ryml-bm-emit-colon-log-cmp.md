## emit benchmark: colon-log

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-colon-log-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-colon-log-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: colon-log

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-colon-log-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-colon-log-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-log: MB/s](./ryml-bm-emit-colon-log-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-colon-log-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-log: CPU time](./ryml-bm-emit-colon-log-cmp-cpu_time_ms.png)](./ryml-bm-emit-colon-log-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                   emit benchmark: colon-log                                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1485.00 | 182.89x | 18189.46% |          2.06 |       0.01x |     -99.45% |
| ryml.tree         | 1902.21 | 234.28x | 23327.78% |          1.61 |       0.00x |     -99.57% |
| fyaml_str_reserve |   41.98 |   5.17x |   416.98% |         72.98 |       0.19x |     -80.66% |
| fyaml_str         |   41.69 |   5.13x |   413.47% |         73.48 |       0.19x |     -80.52% |
| fyaml_ostream     |   39.55 |   4.87x |   387.07% |         77.46 |       0.21x |     -79.47% |
| yamlcpp_          |    8.12 |   1.00x |     0.00% |        377.31 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

