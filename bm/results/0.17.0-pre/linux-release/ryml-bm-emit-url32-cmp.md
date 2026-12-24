## emit benchmark: url32

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-url32-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-url32-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: url32

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-url32-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-url32-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-url32: MB/s](./ryml-bm-emit-url32-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-url32-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-url32: CPU time](./ryml-bm-emit-url32-cmp-cpu_time_ms.png)](./ryml-bm-emit-url32-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                     emit benchmark: url32                                     |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  788.80 | 106.13x | 10512.76% |          0.56 |       0.01x |     -99.06% |
| ryml.tree         |  990.95 | 133.32x | 13232.48% |          0.44 |       0.01x |     -99.25% |
| fyaml_str_reserve |   46.11 |   6.20x |   520.42% |          9.52 |       0.16x |     -83.88% |
| fyaml_str         |   46.10 |   6.20x |   520.21% |          9.52 |       0.16x |     -83.88% |
| fyaml_ostream     |   44.69 |   6.01x |   501.33% |          9.82 |       0.17x |     -83.37% |
| yamlcpp_          |    7.43 |   1.00x |     0.00% |         59.07 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

