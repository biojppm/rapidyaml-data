## emit benchmark: colon-early

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-colon-early-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-colon-early-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: colon-early

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-colon-early-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-colon-early-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-early: MB/s](./ryml-bm-emit-colon-early-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-colon-early-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-early: CPU time](./ryml-bm-emit-colon-early-cmp-cpu_time_ms.png)](./ryml-bm-emit-colon-early-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                  emit benchmark: colon-early                                  |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1765.56 | 212.84x | 21184.13% |          0.45 |       0.00x |     -99.53% |
| ryml.tree         | 2424.86 | 292.32x | 29132.06% |          0.33 |       0.00x |     -99.66% |
| fyaml_str_reserve |   47.28 |   5.70x |   469.92% |         16.95 |       0.18x |     -82.45% |
| fyaml_str         |   47.36 |   5.71x |   470.94% |         16.92 |       0.18x |     -82.48% |
| fyaml_ostream     |   47.18 |   5.69x |   468.81% |         16.98 |       0.18x |     -82.42% |
| yamlcpp_          |    8.30 |   1.00x |     0.00% |         96.58 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

