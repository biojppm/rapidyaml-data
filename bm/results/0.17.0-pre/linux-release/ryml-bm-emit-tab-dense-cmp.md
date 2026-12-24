## emit benchmark: tab-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-tab-dense-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-tab-dense-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: tab-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-tab-dense-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-tab-dense-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-tab-dense: MB/s](./ryml-bm-emit-tab-dense-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-tab-dense-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-tab-dense: CPU time](./ryml-bm-emit-tab-dense-cmp-cpu_time_ms.png)](./ryml-bm-emit-tab-dense-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: tab-dense                                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  836.38 |  23.92x | 2292.32% |          0.87 |       0.04x |     -95.82% |
| ryml.tree         |  911.60 |  26.07x | 2507.46% |          0.80 |       0.04x |     -96.16% |
| fyaml_str_reserve |   40.43 |   1.16x |   15.64% |         17.98 |       0.86x |     -13.53% |
| fyaml_str         |   40.55 |   1.16x |   15.99% |         17.93 |       0.86x |     -13.79% |
| fyaml_ostream     |   38.69 |   1.11x |   10.65% |         18.79 |       0.90x |      -9.63% |
| yamlcpp_          |   34.96 |   1.00x |    0.00% |         20.79 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

