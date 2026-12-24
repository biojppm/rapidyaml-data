## emit benchmark: mid-colon

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-mid-colon-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-mid-colon-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: mid-colon

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-mid-colon-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-mid-colon-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-colon: MB/s](./ryml-bm-emit-mid-colon-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-mid-colon-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-colon: CPU time](./ryml-bm-emit-mid-colon-cmp-cpu_time_ms.png)](./ryml-bm-emit-mid-colon-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: mid-colon                                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  693.37 |  80.86x | 7985.80% |          0.98 |       0.01x |     -98.76% |
| ryml.tree         |  697.47 |  81.34x | 8033.57% |          0.97 |       0.01x |     -98.77% |
| fyaml_str_reserve |  142.38 |  16.60x | 1560.39% |          4.77 |       0.06x |     -93.98% |
| fyaml_str         |  151.56 |  17.67x | 1667.48% |          4.48 |       0.06x |     -94.34% |
| fyaml_ostream     |  132.42 |  15.44x | 1444.23% |          5.13 |       0.06x |     -93.52% |
| yamlcpp_          |    8.58 |   1.00x |    0.00% |         79.25 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

