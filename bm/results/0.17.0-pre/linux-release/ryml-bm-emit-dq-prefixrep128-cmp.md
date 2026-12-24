## emit benchmark: dq-prefixrep128

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-prefixrep128-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-prefixrep128-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-prefixrep128

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-prefixrep128-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-prefixrep128-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefixrep128: MB/s](./ryml-bm-emit-dq-prefixrep128-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-prefixrep128-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefixrep128: CPU time](./ryml-bm-emit-dq-prefixrep128-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-prefixrep128-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                               emit benchmark: dq-prefixrep128                                |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  759.97 |  10.66x |  966.27% |          0.96 |       0.09x |     -90.62% |
| ryml.tree         | 1125.71 |  15.79x | 1479.42% |          0.65 |       0.06x |     -93.67% |
| fyaml_str_reserve |   61.63 |   0.86x |  -13.53% |         11.87 |       1.16x |      15.64% |
| fyaml_str         |   61.41 |   0.86x |  -13.84% |         11.91 |       1.16x |      16.07% |
| fyaml_ostream     |   61.20 |   0.86x |  -14.13% |         11.95 |       1.16x |      16.45% |
| yamlcpp_          |   71.27 |   1.00x |    0.00% |         10.26 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

