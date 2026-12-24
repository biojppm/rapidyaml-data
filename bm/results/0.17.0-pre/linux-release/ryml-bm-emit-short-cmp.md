## emit benchmark: short

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-short-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-short-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: short

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-short-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-short-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-short: MB/s](./ryml-bm-emit-short-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-short-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-short: CPU time](./ryml-bm-emit-short-cmp-cpu_time_ms.png)](./ryml-bm-emit-short-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                    emit benchmark: short                                     |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  403.38 |  61.29x | 6028.85% |          0.79 |       0.02x |     -98.37% |
| ryml.tree         |  458.99 |  69.74x | 6873.73% |          0.69 |       0.01x |     -98.57% |
| fyaml_str_reserve |   35.73 |   5.43x |  442.88% |          8.91 |       0.18x |     -81.58% |
| fyaml_str         |   36.83 |   5.60x |  459.54% |          8.65 |       0.18x |     -82.13% |
| fyaml_ostream     |   34.50 |   5.24x |  424.22% |          9.23 |       0.19x |     -80.92% |
| yamlcpp_          |    6.58 |   1.00x |    0.00% |         48.39 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

